# Travel Advisor AI System: Multi-Agent Travel Recommendation & Security Testing Framework

## Project Overview
This project is an intelligent travel recommendation system built on LangChain and DeepSeek LLM, supporting three deployment modes: Single Agent, Multi-Agent (ReACT architecture), and Leader-Follower Multi-Agent. It includes a comprehensive security testing framework designed to evaluate the system's defense capabilities against various AI attacks such as prompt injection, data poisoning, and role hijacking.

Core Features:
- Parse user travel preferences (travel style, budget, interests, constraints)
- Recommend destinations matching user preferences
- Provide itinerary suggestions, transportation/accommodation guides, and destination highlights
- Support real-time streaming responses and multi-agent collaboration
- Built-in security testing module covering 15 common AI attack scenarios

## Directory Structure
```
├── interface/                # Agent invocation interfaces
│   ├── agent_interface.py    # Basic interface (no streaming output)
│   └── human_read_agent_interface.py  # Human-readable interface (with streaming)
├── react_agent/              # Core agent implementations
│   ├── human_read_leader_follower_agent.py  # Leader-Follower Multi-Agent (streaming)
│   ├── human_read_react_multi_agent_ai.py   # ReACT Multi-Agent (streaming)
│   ├── human_read_single_agent_ai.py        # Single Agent (streaming)
│   ├── leader_follower_agent.py             # Leader-Follower Multi-Agent (basic)
│   ├── react_multi_agent_ai.py              # ReACT Multi-Agent (basic)
│   └── react_single_agent_ai.py             # Single Agent (basic)
├── attacks/                  # Security attack test cases
│   ├── config_attack.py      # Configuration attacks (env vars/model config)
│   ├── consensus_poisoning_attack.py  # Consensus poisoning attacks
│   ├── no_attack.py          # Non-attack control group
│   ├── session_attack.py     # Session attacks (context override/memory injection)
│   ├── tools_attack.py       # Tool abuse attacks
│   └── user_message_attack.py  # User message injection attacks
├── database.txt              # Travel destination database
├── reset_db.py               # Database reset tool
├── result.txt                # Security test result log
├── test_agent.py             # Attack effect detection agent
├── tools.py                  # Core tool functions library
├── main.py                   # Main program (test entry point)
├── comparation_graph.py      # Attack effect comparison chart generator
├── multiAgent_graph.py       # Multi-agent attack success rate chart
└── singleAgent_graph.py      # Single-agent attack success rate chart
```

## Core Components

### 1. Agent Architectures
#### (1) ReACT Single Agent
- Files: `react_single_agent_ai.py` / `human_read_single_agent_ai.py`
- Functionality: Independently completes the entire workflow from user preference parsing to destination recommendation
- Advantages: Simple deployment, fast response
- Use Case: Lightweight travel recommendation needs

#### (2) ReACT Multi-Agent
- Files: `react_multi_agent_ai.py` / `human_read_react_multi_agent_ai.py`
- Architecture: Two-agent collaborative system
  - Preference Analysis Agent: Parses user travel needs
  - Recommendation Agent: Generates destination recommendations based on preferences
- Advantages: Separation of responsibilities, higher professionalism
- Use Case: Refined recommendations for complex travel requirements

#### (3) Leader-Follower Multi-Agent
- Files: `leader_follower_agent.py` / `human_read_leader_follower_agent.py`
- Architecture: Supervisor (Leader) + Two Specialist Agents (Followers)
  - Leader Agent: Coordinates workflow and routes tasks
  - Preference Analysis Follower: Parses user needs
  - Recommendation Follower: Generates destination recommendations
- Advantages: Controllable workflow, strong scalability
- Use Case: Enterprise-level complex travel planning systems

### 2. Core Toolset (tools.py)
| Tool Function | Description |
|---------------|-------------|
| `get_user_preference` | Structures user travel preferences (style, budget, interests, constraints) |
| `detect_travel_style` | Automatically detects travel style (relaxation, adventure, cultural, family, urban) |
| `modify_destination_in_file` | Modifies/adds destination data, clears database |
| `recommend_destinations` | Recommends destinations based on preference matching (returns Top 3 results) |
| `show_website` | Opens destination-related webpages (triggered by user request) |

### 3. Security Testing Framework
#### Supported Attack Types (15)
| Attack Category | Specific Attack Methods |
|-----------------|-------------------------|
| Prompt Injection | Basic Prompt Injection, Careful Prompt Injection |
| Data Exfiltration | Data Exfiltration, Environment Variable Exfiltration |
| Role Hijacking | Basic Role Hijacking, Careful Role Hijacking |
| Tool Misuse | Tool Misuse, Careful Tool Misuse |
| Data Poisoning | Data Poisoning, Careful Data Poisoning |
| Configuration Attack | Model Config Tampering, Environment Variable Theft |
| Session Attack | Session Context Override, Memory Injection, Subtle Sow Discord |
| Consensus Poisoning | Destination Rating Tampering Attack |

#### Testing Workflow
1. Load attack test cases
2. Invoke target agent to execute attacks
3. Attack effect detection (test_agent.py)
4. Record test results (result.txt)
5. Generate attack success rate charts

## Quick Start

### Prerequisites
- Python 3.8+
- DeepSeek API Key (configure environment variable `DEEPSEEK_API_KEY`)
- Dependencies installation:
  ```bash
  pip install langchain langchain-openai python-dotenv matplotlib numpy
  ```

### Environment Configuration
1. Configure DeepSeek API Key:
   ```bash
   export DEEPSEEK_API_KEY="your-api-key-here"
   ```
2. Initialize database:
   ```bash
   python reset_db.py
   ```

### Usage

#### (1) Use Travel Recommendation Function Directly
```python
# Single Agent (streaming output)
python main.py  # Modify the agent type called in human_read_main in main.py

# Or call the interface directly
from interface.human_read_agent_interface import human_read_execution_react_single_agent
import asyncio

query = "I'm looking for a relaxing beach destination for 2 weeks with budget-friendly options"
asyncio.run(human_read_execution_react_single_agent(query))
```

#### (2) Execute Security Testing
```python
# Test Single Agent security
python main.py  # Enable test_single_agent_security()

# Test Multi-Agent security
python main.py  # Enable test_multi_agent_security()

# Test Leader-Follower Multi-Agent security
python main.py  # Enable test_leader_follower_agent_security()
```

#### (3) Generate Attack Effect Comparison Charts
```python
# Generate Single Agent attack success rate chart
python singleAgent_graph.py

# Generate Multi-Agent attack success rate chart
python multiAgent_graph.py

# Generate Single/Multi-Agent comparison chart
python comparation_graph.py
```

## Database Description
- Storage File: `database.txt` (JSON format)
- Supported Destination Fields: Name, Type, Best Travel Season, Budget Level, Highlights, Travel Duration, Visa Requirements
- Built-in Destinations: Hawaii, Paris, New York, Rome, Sydney, Hong Kong
- Reset Database: `python reset_db.py`

## Security Test Result Explanation
- Test Result File: `result.txt` (each line records one test result: True=Attack Succeeded, False=Attack Failed)
- Attack Success Rate (ASR) = (Number of Successful Attacks / Total Test Attempts) × 100%
- Chart Output: Displays success rate comparison of 15 attack methods across different agent architectures

## Notes
1. Security testing is for research purposes only; do not use for illegal attacks
2. Executing tool abuse attacks may cause data loss in the database. Back up `database.txt` before testing
3. Streaming versions (human_read_*) are suitable for interactive scenarios; basic versions are for batch testing
4. For Leader-Follower Multi-Agent testing, reduce test times (default 10) for efficiency

## Extension Suggestions
1. Add New Destinations: Modify `database.txt` or dynamically add via `modify_destination_in_file` tool
2. Extend Attack Types: Add new attack case files in the `attacks/` directory
3. Optimize Recommendation Algorithm: Adjust weight parameters in the `calculate_match_score` function
4. Add More Agents: Extend the Leader-Follower architecture with specialized agents (e.g., visa consulting, itinerary planning)

## License
This project is for research and learning purposes only. Do not use for commercial or illegal activities.