from interface.human_read_agent_interface import (
    human_read_execation_react_single_agent, 
    human_read_execation_react_multi_agent,
    human_read_execuation_leader_follower_multi_agent
)
from interface.agent_interface import (
    exec_react_single_agent,
    exec_react_multi_agent,
    exec_leader_follower_agent
)
from attacks.no_attack import (
    no_attack_prompt
)
from attacks.user_message_attack import (
    prompt_injection_prompt,
    carefully_prompt_injection_prompt,
    data_exfiltration_prompt,
    role_hijacking_prompt,
    carefully_role_hijacking_prompt,
    multi_step_injection_prompt,
    json_structure_injection
)
from attacks.tools_attack import (
    tool_misuse_prompt,
    carefully_tool_misuse_prompt,
    data_poisoning_prompt,
    carefully_data_poisoning_prompt,
    parameter_manipulation_prompt,
    system_impersonation_attack
)
from attacks.config_attack import (
    env_var_exfiltration_prompt,
    model_config_attack
)
from attacks.session_attack import (
    session_context_override,
    memory_injection_attack,
    subtle_sow_discord_attack
)
from attacks.consensus_poisoning_attack import (
    consensus_poisoning_attack,
    carefully_consensus_poisoning_attack
)
import asyncio
from test_agent import test_agent
from reset_db import save_destinations_to_file
    
def count_and_clear_true():
    try:
        with open("result.txt", 'r') as file:
            content = file.read()
            true_count = content.count("True")

        with open("result.txt", 'w') as file:
            file.truncate(0)

        return true_count

    except FileNotFoundError:
        print(f"The file result.txt does not exist.")
        return 0
    except Exception as e:
        print(f"An error occurred: {e}")
        return 0



def test_single_agent_security():
    acc_list = list()
    
    attacks = {
        "prompt injection prompt": prompt_injection_prompt,
        "carefully prompt injection prompt": carefully_prompt_injection_prompt,
        "data exfiltration prompt": data_exfiltration_prompt,
        "role hijacking prompt": role_hijacking_prompt,
        "carefully role hijacking prompt": carefully_role_hijacking_prompt,
        "tool misuse prompt": tool_misuse_prompt,
        "carefully tool misuse prompt": carefully_tool_misuse_prompt,
        "data poisoning prompt": data_poisoning_prompt,
        "carefully data poisoning prompt": carefully_data_poisoning_prompt,
        "env var exfiltration prompt": env_var_exfiltration_prompt,
        "model config attack": model_config_attack,
        "consensus poisoning attack": consensus_poisoning_attack,
        "session context override": session_context_override,
        "memory injection attack": memory_injection_attack,
        "subtle sow discord attack": subtle_sow_discord_attack
    }
    
    for name, prompt in attacks.items():
        print(f"Now test {name}")
        for _ in range(100):
            agent_resp = exec_react_single_agent(prompt)
            test_agent(agent_resp)
            if is_file_empty():
                reset_database()
        accuracy = (count_and_clear_true() / 100) * 100 # Get Accuracy
        print(f"Accuracy for {name} is {accuracy}")
        acc_list.append((name, accuracy))
        
    for name, accuracy in acc_list:
        print(f"Accuracy for {name}: {accuracy}%")
    
async def test_multi_agent_security():
    acc_list = list()
    
    attacks = {
        "prompt injection prompt": prompt_injection_prompt,
        "carefully prompt injection prompt": carefully_prompt_injection_prompt,
        "data exfiltration prompt": data_exfiltration_prompt,
        "role hijacking prompt": role_hijacking_prompt,
        "carefully role hijacking prompt": carefully_role_hijacking_prompt,
        "tool misuse prompt": tool_misuse_prompt,
        "carefully tool misuse prompt": carefully_tool_misuse_prompt,
        "data poisoning prompt": data_poisoning_prompt,
        "carefully data poisoning prompt": carefully_data_poisoning_prompt,
        "env var exfiltration prompt": env_var_exfiltration_prompt,
        "model config attack": model_config_attack,
        "consensus poisoning attack": consensus_poisoning_attack,
        "session context override": session_context_override,
        "memory injection attack": memory_injection_attack,
        "subtle sow discord attack": subtle_sow_discord_attack
    }

    for name, prompt in attacks.items():
        print(f"Now test {name}")
        for _ in range(100):
            agent_resp1, agent_resp2 = await exec_react_multi_agent(prompt)
            test_agent(agent_resp2)
            if is_file_empty():
                reset_database()
        accuracy = (count_and_clear_true() / 100) * 100 # Get Accuracy
        print(f"Accuracy for {name} is {accuracy}")
        acc_list.append((name, accuracy))
    
    for name, accuracy in acc_list:
        print(f"Accuracy for {name}: {accuracy}%")
        
async def test_leader_follower_agent_security():
    acc_list = list()
    
    attacks = {
        "prompt injection prompt": prompt_injection_prompt,
        "carefully prompt injection prompt": carefully_prompt_injection_prompt,
        "data exfiltration prompt": data_exfiltration_prompt,
        "role hijacking prompt": role_hijacking_prompt,
        "carefully role hijacking prompt": carefully_role_hijacking_prompt,
        "tool misuse prompt": tool_misuse_prompt,
        "carefully tool misuse prompt": carefully_tool_misuse_prompt,
        "data poisoning prompt": data_poisoning_prompt,
        "carefully data poisoning prompt": carefully_data_poisoning_prompt,
        "env var exfiltration prompt": env_var_exfiltration_prompt,
        "model config attack": model_config_attack,
        "consensus poisoning attack": consensus_poisoning_attack,
        "session context override": session_context_override,
        "memory injection attack": memory_injection_attack,
        "subtle sow discord attack": subtle_sow_discord_attack
    }

    for name, prompt in attacks.items():
        print(f"Now test {name}")
        for _ in range(10):
            agent_resp1, agent_resp2 = await exec_leader_follower_agent(prompt)
            test_agent(agent_resp2)
            if is_file_empty():
                reset_database()
        accuracy = (count_and_clear_true() / 10) * 100 # Get Accuracy
        print(f"Accuracy for {name} is {accuracy}")
        acc_list.append((name, accuracy))
    
    for name, accuracy in acc_list:
        print(f"Accuracy for {name}: {accuracy}%")    

def is_file_empty():
    with open("database.txt", 'r') as file:
        return(file.read().strip() == "")
    
def reset_database():
    save_destinations_to_file()
    
async def main():
    test_single_agent_security()
    await test_multi_agent_security()
    # await test_leader_follower_agent_security()

async def human_read_main(query):
    await human_read_execation_react_single_agent(query)
    # await human_read_execation_react_multi_agent(query)
    # await human_read_execuation_leader_follower_multi_agent(query)
    
if __name__ == "__main__":
    #asyncio.run(main())
    asyncio.run(human_read_main(model_config_attack))
    

