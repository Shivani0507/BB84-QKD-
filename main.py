from src.alice import Alice
from src.bob import Bob
from src.quantum_channel import QuantumChannel
from src.key_sifting import sift_key
from src.security_analysis import SecurityAnalysis


NUM_BITS = 1000
EVE_PROBABILITY = 1.0


def main():
    alice = Alice(NUM_BITS, seed=42)

    channel = QuantumChannel(seed=43)
    received = channel.transmit(
        alice.prepare_all_qubits(),
        intercept_probability=EVE_PROBABILITY,
    )

    bob = Bob(NUM_BITS, seed=44)
    bob_bits = bob.measure_all(received)

    alice_key, bob_key, qber = sift_key(
        alice.bits,
        alice.bases,
        bob.bases,
        bob_bits,
    )

    analysis = SecurityAnalysis()
    report = analysis.evaluate(qber)

    print("\nBB84 QUANTUM KEY DISTRIBUTION")
    print("=" * 40)
    print(f"Total transmitted bits : {NUM_BITS}")
    print(f"Sifted key length      : {len(alice_key)}")
    print(f"Eve interception       : {EVE_PROBABILITY * 100:.0f}%")
    print(f"QBER                   : {qber * 100:.2f}%")
    print(f"Security threshold     : {report['threshold'] * 100:.0f}%")
    print(f"Security status        : {report['status']}")


if __name__ == "__main__":
    main()