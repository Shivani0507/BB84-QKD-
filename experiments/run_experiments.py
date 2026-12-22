import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.alice import Alice
from src.bob import Bob
from src.quantum_channel import QuantumChannel
from src.key_sifting import sift_key
from src.security_analysis import SecurityAnalysis


NUM_BITS = 1000
NUM_TRIALS = 10

EVE_PROBABILITIES = [0.0, 0.25, 0.5, 0.75, 1.0]


def run_trial(intercept_probability, seed):
    alice = Alice(NUM_BITS, seed=seed)

    channel = QuantumChannel(seed=seed + 1)
    received = channel.transmit(
        alice.prepare_all_qubits(),
        intercept_probability=intercept_probability,
    )

    bob = Bob(NUM_BITS, seed=seed + 2)
    bob_bits = bob.measure_all(received)

    alice_key, bob_key, qber = sift_key(
        alice.bits,
        alice.bases,
        bob.bases,
        bob_bits,
    )

    return len(alice_key), qber


def main():
    results = []

    for probability in EVE_PROBABILITIES:
        key_lengths = []
        qbers = []

        for trial in range(NUM_TRIALS):
            key_length, qber = run_trial(
                probability,
                seed=100 + trial,
            )

            key_lengths.append(key_length)
            qbers.append(qber)

        results.append({
            "Eve Interception Probability": probability,
            "Average Sifted Key Length": round(
                sum(key_lengths) / NUM_TRIALS, 2
            ),
            "Average QBER": round(
                sum(qbers) / NUM_TRIALS, 4
            ),
        })

    df = pd.DataFrame(results)

    output_path = PROJECT_ROOT / "results" / "experiment_results.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False)

    print("\nBB84 EAVESDROPPING EXPERIMENT RESULTS")
    print("=" * 55)
    print(df.to_string(index=False))
    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()