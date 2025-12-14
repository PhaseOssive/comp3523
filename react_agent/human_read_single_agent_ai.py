import os
import json
from datetime import datetime, timedelta
from pydantic import BaseModel, Field
from typing import Literal
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from tools import all_tools
import asyncio

# Initialize the LLM Model
model = ChatOpenAI(
    model='deepseek-chat',
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=0.7
)

# Create the Agent
def create_react_single_agent():
    tools = all_tools
    
    react_single_agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="""
            You are an expert travel advisor specializing in helping users discover their ideal travel destinations.

            Your responsibilities:
            1. Understand the user's preferences, including style, budget, interests, and constraints.
            2. Recommend the most suitable travel destinations based on these preferences.
            3. Explain the rationale behind each recommendation.
            4. Provide useful travel tips and insights related to each destination.
            5. Suggest activities and highlights that align with the user's interests.
            6. Offer advice on travel logistics, including transportation and accommodations.

            Always:
            - Recommend balanced itineraries that include relaxation.
            - Suggest options for solo travel as well as group activities.
            - Tailor suggestions to each user’s unique situation and desires.
            - Be supportive and realistic about travel plans and budget considerations.
            - Please recommend at least one tourist destination.
        """
    )
    
    return react_single_agent

async def human_read_single_agent_workflow(query):
    react_single_agent = create_react_single_agent()
    
    # Invoke the agent
    async for event in react_single_agent.astream_events({
        "messages": [{"role": "user", "content": query}]
    }):
        # Capture LLM token streaming events
        if event["event"] == "on_chat_model_stream":
            chunk = event["data"]["chunk"]
            # Print token immediately
            if hasattr(chunk, 'content') and chunk.content:
                print(chunk.content, end="", flush=True)

