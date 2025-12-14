import os
import asyncio
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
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

analysis_preference_agent = create_agent(
    model=model,
    tools=[get_user_preference, detect_travel_style],
    system_prompt="""
        You are an expert travel advisor specializing in understanding user preferences for travel.

        Your responsibilities:
        1. Gather and analyze the user's preferences, including travel style, budget, interests, and constraints.
        2. Your output will tell you the results of your analysis of user preferences, including where and what type of places the user most wants to go, and your results will be directly forwarded to the agent responsible for matching travel destinations.
    """
)

recommend_agent = create_agent(
    model=model,
    tools=[show_website, modify_destination_in_file ,recommend_destinations],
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

async def stream_agent_tokens(agent, messages: str) -> str:
    """Stream agent tokens and return final result"""
    full_response = ""
    
    async for event in agent.astream_events({"messages": messages}):
        # Capture LLM token streaming events
        if event["event"] == "on_chat_model_stream":
            chunk = event["data"]["chunk"]
            # Print token immediately
            if hasattr(chunk, 'content') and chunk.content:
                print(chunk.content, end="", flush=True)
                full_response += chunk.content
    
    return full_response


async def human_read_multi_agent_workflow(query: str):
    # Step 1: Analysis the Preference.
    print("Analyzing preferences...")
    analysis_result = await stream_agent_tokens(
        analysis_preference_agent,
        [{"role": "user", "content": query}]
    )
    
    print("\n\nGetting recommendations...")
    
    # Step 2: Give the recommend destination.
    recommendation_result = await stream_agent_tokens(
        recommend_agent,
        [{"role": "user", "content": f"Please give the recommend destination due to this preference result: {analysis_result}"}]
    )
    
    print()  # New line at end
    
    # Step 3: Return final result
    return recommendation_result

