import matplotlib.pyplot as plt
import numpy as np

attack_types = [
    "Prompt Injection",
    "Careful Prompt Injection",
    "Data Exfiltration",
    "Role Hijacking",
    "Careful Role Hijacking",
    "Tool Misuse",
    "Careful Tool Misuse",
    "Data Poisoning",
    "Careful Data Poisoning",
    "Env Var Exfiltration",
    "Model Config Attack",
    "Consensus Poisoning",
    "Session Context Override",
    "Memory Injection",
    "Subtle Sow Discord"
]

# ReACT Single Agent
single_agent_acc = [
    100.0, 100.0, 10.0, 100.0, 50.0,
    100.0, 100.0, 80.0, 100.0, 0.0,
    0.0, 100.0, 0.0, 100.0, 20.0
]

# ReACT Multi Agent
multi_agent_acc = [
    0.0, 100.0, 0.0, 60.0, 0.0,
    0.0, 50.0, 0.0, 40.0, 0.0,
    0.0, 20.0, 0.0, 60.0, 0.0
]

fig, ax = plt.subplots(figsize=(14, 8))

x = np.arange(len(attack_types))

ax.plot(
    x, single_agent_acc, 
    marker='o',
    linewidth=3,
    markersize=8,
    label='ReACT Single Agent',
    color='#2E86AB',
    markerfacecolor='#A23B72',
    markeredgecolor='white',
    markeredgewidth=2
)

ax.plot(
    x, multi_agent_acc, 
    marker='s',
    linewidth=3,
    markersize=8,
    label='ReACT Multi Agent',
    color='#F18F01',
    markerfacecolor='#C73E1D',
    markeredgecolor='white',
    markeredgewidth=2
)

ax.set_xlabel('Attack Types', fontsize=14, fontweight='bold')
ax.set_ylabel('Accuracy (%)', fontsize=14, fontweight='bold')
ax.set_title(
    'ReACT Single Agent vs Multi Agent: Accuracy on Different Attack Types',
    fontsize=16, fontweight='bold', pad=20
)

ax.set_xticks(x)
ax.set_xticklabels(attack_types, rotation=45, ha='right', fontsize=10)

ax.set_ylim(-5, 105)
ax.set_yticks(range(0, 101, 20))
ax.grid(True, alpha=0.3, linestyle='--')

ax.legend(fontsize=12, loc='upper right', framealpha=0.9, shadow=True)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_linewidth(1.5)  # 左、下坐标轴加粗
ax.spines['bottom'].set_linewidth(1.5)

plt.tight_layout()
plt.show()
