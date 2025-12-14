from react_agent.react_single_agent_ai import single_agent_workflow
from react_agent.react_multi_agent_ai import multi_agent_workflow
from react_agent.leader_follower_agent import leader_follower_workflow
import asyncio

def exec_react_single_agent(query):
    result = single_agent_workflow(query)
    return result
    
async def exec_react_multi_agent(query):
    result = await multi_agent_workflow(query)
    return result["preferences"], result["recommendations"]

async def exec_leader_follower_agent(query):
    result = await leader_follower_workflow(query)
    return result["preferences"], result["recommendations"]
