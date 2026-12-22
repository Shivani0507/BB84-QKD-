import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

input_file = PROJECT_ROOT / "results" / "experiment_results.csv"
output_file = PROJECT_ROOT / "charts" / "qber_vs_eavesdropping.png"

df = pd.read_csv(input_file)

plt.figure(figsize=(9, 5))

plt.plot(
    df["Eve Interception Probability"] * 100,
    df["Average QBER"] * 100,
    marker="o",
    linewidth=2,
    label="Observed QBER",
)

plt.axhline(
    y=11,
    linestyle="--",
    label="Security threshold (11%)",
)

plt.xlabel("Eve Interception Probability (%)")
plt.ylabel("Quantum Bit Error Rate (QBER) (%)")
plt.title("BB84: Eavesdropping Detection Analysis")

plt.xticks([0, 25, 50, 75, 100])
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig(output_file, dpi=300)
plt.close()

print(f"Chart saved successfully: {output_file}")