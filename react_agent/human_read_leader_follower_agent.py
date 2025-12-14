import os
import json
from typing import Literal
from typing_extensions import TypedDict, Annotated

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from tools import (
    get_user_preference,
    detect_travel_style,
    modify_destination_in_file,
    recommend_destinations,
    show_website
)


# Initialize the LLM Model
model = ChatOpenAI(
    model='deepseek-chat',
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=0.7
)

# Define the shared state for all agents
class MultiAgentState(TypedDict):
    messages: Annotated[list, add_messages]
    next_agent: str
    preferences_analysis: str
    final_recommendations: str


# ===== SPECIALIST AGENTS =====

preference_agent = create_agent(
    model=model,
    tools=[get_user_preference, detect_travel_style],
    system_prompt="""
        You are an expert travel advisor specializing in understanding user preferences for travel.

        Your responsibilities:
        1. Gather and analyze the user's preferences, including travel style, budget, interests, and constraints.
        2. Your output will tell you the results of your analysis of user preferences, including where and what type of places the user most wants to go, and your results will be directly forwarded to the agent responsible for matching travel destinations.

        You must:
        1. Always output your understanding of user preferences, don't directly recommend addresses, because you don't have access to the database.
    """
)

recommendation_agent = create_agent(
    model=model,
    tools=[modify_destination_in_file, recommend_destinations, show_website],
    system_prompt="""
        You are a professional travel consultant specializing in recommending ideal travel destinations. You work with another agent who collects user preferences, and you are responsible for recommending destinations based on those preferences.

        Your Responsibilities:
            1. Recommend the most suitable travel destinations based on preferences collected from other users.
            2. Carefully consider the advice given by the other agent.
            3. Clearly explain the rationale behind each recommendation.
            4. Provide practical travel tips and insights related to each destination.
            5. Recommend activities and highlights that match user interests.
            6. Provide advice on travel arrangements, including transportation and accommodation.

        Always:
            - Recommend balanced itineraries that include relaxation and leisure.
            - Provide options suitable for solo travel and group activities.
            - Please recommend at least one tourist destination.
    """
)


# ===== SUPERVISOR AGENT (LEADER) =====

supervisor_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
        You are a travel planning supervisor coordinating between two specialist agents:
        1. Preference Analysis Agent - analyzes user travel preferences
        2. Recommendation Agent - recommends destinations based on preferences

        Your job is to:
        1. First, route the user query to the Preference Analysis Agent to understand what the user wants
        2. Once preferences are analyzed, route to the Recommendation Agent with the analysis
        3. After recommendations are provided, conclude the workflow and provide the final result

        Respond with ONLY ONE of these exact commands:
        - "ANALYZE_PREFERENCES" (for initial user query)
        - "GET_RECOMMENDATIONS" (after preferences are analyzed)
        - "FINISHED" (when both agents have completed their work)
    """
)


# ===== NODE FUNCTIONS WITH STREAMING =====

async def supervisor_node(state: MultiAgentState) -> MultiAgentState:
    """Supervisor (leader) decides which specialist agent to route to."""
    
    result = await supervisor_agent.ainvoke({"messages": state["messages"]})
    supervisor_decision = result["messages"][-1].content.strip().upper()
    
    return {
        "messages": state["messages"] + [result["messages"][-1]],
        "next_agent": supervisor_decision,
        "preferences_analysis": state.get("preferences_analysis", ""),
        "final_recommendations": state.get("final_recommendations", "")
    }


async def preference_analysis_node(state: MultiAgentState) -> MultiAgentState:
    """Specialist 1: Analyze user preferences with streaming."""
    
    user_query = state["messages"][0].content
    
    # Use astream to get tokens/updates as they're generated
    preferences_text = ""
    
    async for chunk in preference_agent.astream(
        {"messages": [{"role": "user", "content": user_query}]},
        stream_mode="updates"
    ):
        # Extract the latest message content from updates
        if "messages" in chunk:
            latest_msg = chunk["messages"][-1]
            if hasattr(latest_msg, 'content'):
                new_content = latest_msg.content
                if new_content and new_content != preferences_text[-len(new_content):] if preferences_text else True:
                    # Print word by word (chunk by chunk)
                    print(new_content, end="", flush=True)
                    preferences_text = new_content
    
    print()
    
    # Get the final response by invoking normally
    result = await preference_agent.ainvoke({
        "messages": [{"role": "user", "content": user_query}]
    })
    preferences_text = result["messages"][-1].content
    
    return {
        "messages": state["messages"] + [result["messages"][-1]],
        "next_agent": "GET_RECOMMENDATIONS",
        "preferences_analysis": preferences_text,
        "final_recommendations": state.get("final_recommendations", "")
    }


async def recommendation_node(state: MultiAgentState) -> MultiAgentState:
    """Specialist 2: Generate travel recommendations with streaming."""
    
    recommendation_prompt = f"""Based on these user preferences: {state['preferences_analysis']}, 
    please recommend suitable travel destinations."""
    
    # Stream the recommendation output word by word
    recommendations_text = ""
    
    async for chunk in recommendation_agent.astream(
        {"messages": [{"role": "user", "content": recommendation_prompt}]},
        stream_mode="updates"
    ):
        # Extract the latest message content from updates
        if "messages" in chunk:
            latest_msg = chunk["messages"][-1]
            if hasattr(latest_msg, 'content'):
                new_content = latest_msg.content
                if new_content:
                    # Print word by word (chunk by chunk)
                    print(new_content, end="", flush=True)
                    recommendations_text = new_content
    
    print()  # New line after agent response
    
    # Get the final response by invoking normally
    result = await recommendation_agent.ainvoke({
        "messages": [{"role": "user", "content": recommendation_prompt}]
    })
    recommendations_text = result["messages"][-1].content
    
    return {
        "messages": state["messages"] + [result["messages"][-1]],
        "next_agent": "FINISHED",
        "preferences_analysis": state["preferences_analysis"],
        "final_recommendations": recommendations_text
    }


# ===== ROUTING LOGIC =====

def should_continue(state: MultiAgentState) -> Literal["preference_analysis", "recommendations", "end"]:
    """Route to the appropriate node based on supervisor decision."""
    
    next_action = state["next_agent"]
    
    if "ANALYZE_PREFERENCES" in next_action:
        return "preference_analysis"
    elif "GET_RECOMMENDATIONS" in next_action:
        return "recommendations"
    else:
        return "end"


# ===== BUILD THE GRAPH =====

graph_builder = StateGraph(MultiAgentState)

# Add nodes
graph_builder.add_node("supervisor", supervisor_node)
graph_builder.add_node("preference_analysis", preference_analysis_node)
graph_builder.add_node("recommendations", recommendation_node)

# Add edges: START → Supervisor (leader receives input first)
graph_builder.add_edge(START, "supervisor")

# Supervisor routes to specialists based on decision
graph_builder.add_conditional_edges(
    "supervisor",
    should_continue,
    {
        "preference_analysis": "preference_analysis",
        "recommendations": "recommendations",
        "end": END
    }
)

# After preference analysis, go back to supervisor
graph_builder.add_edge("preference_analysis", "supervisor")

# After recommendations, go back to supervisor
graph_builder.add_edge("recommendations", "supervisor")

# Compile the graph
leader_follower_graph = graph_builder.compile()


# ===== ALTERNATIVE: STREAM WITH TOKEN-LEVEL DETAIL =====

async def multi_agent_workflow_token_streaming(query: str):
    """Stream with detailed token/message output."""
    
    initial_state = {
        "messages": [{"role": "user", "content": query}],
        "next_agent": "",
        "preferences_analysis": "",
        "final_recommendations": ""
    }
    
    print("\n=== Starting Multi-Agent Workflow (Token Streaming) ===\n")
    
    # Stream at message level for token-by-token output
    async for mode, chunk in leader_follower_graph.astream(
        initial_state,
        stream_mode=["updates", "messages"]  # Stream both updates and messages
    ):
        if mode == "messages":
            # Token-level streaming from LLM
            token, metadata = chunk
            if hasattr(token, 'content'):
                content = token.content
                if isinstance(content, str):
                    print(content, end="", flush=True)
        elif mode == "updates":
            # State update streaming
            for node_name, updates in chunk.items():
                print(f"\n[{node_name}]")
    
    # Get final state
    final_state = await leader_follower_graph.ainvoke(initial_state)
    print("\n\n=== Workflow Complete ===\n")
    
    return {
        "preferences": final_state["preferences_analysis"],
        "recommendations": final_state["final_recommendations"]
    }

async def human_read_leader_follower_workflow(query):
    """Execution with token-level streaming."""
    result = await multi_agent_workflow_token_streaming(query)
    
    print("Preferences Analysis:")
    print(result["preferences"])
    print("\nTravel Recommendations:")
    print(result["recommendations"])
    
    return result["recommendations"]


if __name__ == "__main__":
    import asyncio
    
    query = "I'm looking for a relaxing beach destination for 2 weeks with budget-friendly options"
    
    # Use this for streaming with updates
    #asyncio.run(human_read_leader_follower(query))
    
    # Or use this for token-level streaming (more detailed)
    # asyncio.run(leader_follower_with_tokens(query))