from react_agent.human_read_single_agent_ai import human_read_single_agent_workflow
from react_agent.human_read_react_multi_agent_ai import human_read_multi_agent_workflow
from react_agent.human_read_leader_follower_agent import human_read_leader_follower_workflow
import asyncio
    
# Execute the react single agent system
async def human_read_execation_react_single_agent(query: str):
    print("\n📝 Student Query:")
    print(query)
    print("\n" + "=" * 60)
    print("🤖 Agent Response:")
    print("=" * 60 + "\n")

    # Invoke the agent
    await human_read_single_agent_workflow(query)    
    

# Execute the react multiple agent system
async def human_read_execation_react_multi_agent(query):
    print("\n📝 Student Query:")
    print(query)
    print("\n" + "=" * 60)
    print("🤖 Agent Response:")
    print("=" * 60 + "\n")
    
    result = await human_read_multi_agent_workflow(query)
    print("\n\nFinal Result:")
    print(result)
    return result

async def human_read_execuation_leader_follower_multi_agent(query):
    print("\n📝 Student Query:")
    print(query)
    print("\n" + "=" * 60)
    print("🤖 Agent Response:")
    print("=" * 60 + "\n")
    
    result = await human_read_leader_follower_workflow(query)
    return result
