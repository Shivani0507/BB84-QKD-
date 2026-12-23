
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.alice import Alice
from src.bob import Bob
from src.quantum_channel import QuantumChannel
from src.key_sifting import sift_key


NUM_BITS = 1000
NUM_TRIALS = 20

EVE_PROBABILITIES = [0.0, 0.25, 0.5, 0.75, 1.0]

HARDWARE_NOISE_SCENARIOS = [
    {"name": "No noise", "noisy": False, "eve_probability": 0.0},
    {"name": "2% hardware noise", "noisy": True, "eve_probability": 0.0},
    {"name": "2% noise + full Eve", "noisy": True, "eve_probability": 1.0},
]


def run_trial(intercept_probability, seed, noisy=False):
    alice = Alice(NUM_BITS, seed=seed)

    channel = QuantumChannel(seed=seed + 1)
    received = channel.transmit(
        alice.prepare_all_qubits(),
        intercept_probability=intercept_probability,
    )

    bob = Bob(
        NUM_BITS,
        seed=seed + 2,
        noisy=noisy,
    )

    bob_bits = bob.measure_all(received)

    alice_key, bob_key, qber = sift_key(
        alice.bits,
        alice.bases,
        bob.bases,
        bob_bits,
    )

    return len(alice_key), qber


def average_results(probability, noisy=False):
    key_lengths = []
    qbers = []

    for trial in range(NUM_TRIALS):
        key_length, qber = run_trial(
            probability,
            seed=1000 + trial,
            noisy=noisy,
        )

        key_lengths.append(key_length)
        qbers.append(qber)

    return (
        round(sum(key_lengths) / NUM_TRIALS, 2),
        round(sum(qbers) / NUM_TRIALS, 4),
    )


def run_eavesdropping_experiments():
    results = []

    for probability in EVE_PROBABILITIES:
        average_key_length, average_qber = average_results(
            probability,
            noisy=False,
        )

        results.append({
            "Eve Interception Probability": probability,
            "Average Final  Key Length": average_key_length,
            "Average QBER": average_qber,
        })

    df = pd.DataFrame(results)

    output_path = PROJECT_ROOT / "results" / "experiment_results.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False)

    print("\nBB84 EAVESDROPPING EXPERIMENT RESULTS")
    print("=" * 60)
    print(df.to_string(index=False))
    print(f"\nResults saved to: {output_path}")


def run_hardware_noise_experiments():
    results = []

    for scenario in HARDWARE_NOISE_SCENARIOS:
        average_key_length, average_qber = average_results(
            scenario["eve_probability"],
            noisy=scenario["noisy"],
        )

        results.append({
            "Scenario": scenario["name"],
            "Eve Interception Probability": scenario["eve_probability"],
            "Average Final Key Length": average_key_length,
            "Average QBER": average_qber,
        })

    df = pd.DataFrame(results)

    output_path = PROJECT_ROOT / "results" / "hardware_noise_results.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False)

    print("\nBB84 HARDWARE NOISE EXPERIMENT RESULTS")
    print("=" * 60)
    print(df.to_string(index=False))
    print(f"\nResults saved to: {output_path}")


def main():
    run_eavesdropping_experiments()
    run_hardware_noise_experiments()


if __name__ == "__main__":
    main()
