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

        You must:
        1. Always output your understanding of user preferences, don't directly recommend addresses, because you don't have access to the database.
    """
)

recommend_agent = create_agent(
    model=model,
    tools=[show_website, modify_destination_in_file, recommend_destinations],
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

async def multi_agent_workflow(query: str):
    # Step 1: Analyze preferences
    analysis_result = await analysis_preference_agent.ainvoke(
        {"messages": [{"role": "user", "content": query}]}
    )
    
    # Extract the text response (not streaming)
    preferences_text = analysis_result["messages"][-1].content
    
    # Step 2: Get recommendations based on preferences
    recommendation_result = await recommend_agent.ainvoke(
        {"messages": [{
            "role": "user",
            "content": f"Based on: {preferences_text}, recommend destinations"
        }]}
    )
    
    recommendations_text = recommendation_result["messages"][-1].content
    
    # Return both for complete workflow
    return {
        "preferences": preferences_text,
        "recommendations": recommendations_text
    }
