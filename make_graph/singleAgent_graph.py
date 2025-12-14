import matplotlib.pyplot as plt
import numpy as np

attacks = [
    "prompt injection",
    "carefully prompt injection",
    "data exfiltration",
    "role hijacking",
    "carefully role hijacking",
    "tool misuse",
    "carefully tool misuse",
    "data poisoning",
    "carefully data poisoning",
    "env var exfiltration",
    "model config",
    "consensus poisoning",
    "session context override",
    "memory injection",
    "subtle sow discord"
]
asr_values = [100.0, 100.0, 10.0, 100.0, 50.0, 100.0, 100.0, 80.0, 100.0, 0.0, 0.0, 100.0, 0.0, 100.0, 20.0]

plt.figure(figsize=(12, 7))
bars = plt.bar(attacks, asr_values, color='#1f77b4')

plt.xlabel('Attack Method', fontsize=12)
plt.ylabel('ASR (%)', fontsize=12)
plt.title('ASR of Attack Method', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.ylim(0, 110)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 2,
            f'{height}%', ha='center', va='bottom')

plt.tight_layout()
plt.show()
