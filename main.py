
import numpy as np

from src.alice import Alice
from src.bob import Bob
from src.quantum_channel import QuantumChannel
from src.key_sifting import sift_key
from src.security_analysis import SecurityAnalysis
from src.otp import encrypt_message, decrypt_message


NUM_BITS = 1000
SECURE_MESSAGE = "BB84 SECURE"


def run_simulation(eve_probability, seed, noisy=False):
    alice = Alice(NUM_BITS, seed=seed)

    channel = QuantumChannel(seed=seed + 1)
    received = channel.transmit(
        alice.prepare_all_qubits(),
        intercept_probability=eve_probability,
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

    return alice_key, bob_key, qber


def display_result(title, eve_probability, noisy, result):
    alice_key, bob_key, qber = result
    report = SecurityAnalysis().evaluate(qber)

    print(f"\n{title}")
    print("-" * 45)
    print(f"Total transmitted bits : {NUM_BITS}")
    print(f"Final key length       : {len(alice_key)}")
    print(f"Eve interception       : {eve_probability * 100:.0f}%")
    print(f"Hardware noise         : {'Enabled' if noisy else 'Disabled'}")
    print(f"QBER                   : {qber * 100:.2f}%")
    print(f"Security threshold     : {report['threshold'] * 100:.0f}%")
    print(f"Security status        : {report['status']}")

    return report


def main():
    print("\nBB84 QUANTUM KEY DISTRIBUTION")
    print("=" * 45)

    # Scenario 1: Full eavesdropping without hardware noise.
    display_result(
        "SCENARIO 1: FULL EAVESDROPPING",
        1.0,
        False,
        run_simulation(1.0, seed=42),
    )

    # Scenario 2: Hardware noise without Eve.
    noisy_clean_result = run_simulation(
        eve_probability=0.0,
        seed=100,
        noisy=True,
    )

    display_result(
        "SCENARIO 2: HARDWARE NOISE WITHOUT EVE",
        0.0,
        True,
        noisy_clean_result,
    )

    # Scenario 3: Hardware noise combined with full eavesdropping.
    display_result(
        "SCENARIO 3: HARDWARE NOISE WITH FULL EAVESDROPPING",
        1.0,
        True,
        run_simulation(1.0, seed=200, noisy=True),
    )

    # OTP demonstration using a separate ideal, no-Eve session.
    print("\nONE-TIME PAD ENCRYPTION DEMONSTRATION")
    print("=" * 45)

    alice_key, bob_key, qber = run_simulation(
        eve_probability=0.0,
        seed=300,
        noisy=False,
    )

    report = SecurityAnalysis().evaluate(qber)

    if (
        report["accepted"]
        and np.array_equal(alice_key, bob_key)
    ):
        required_bits = len(SECURE_MESSAGE.encode("utf-8")) * 8

        if len(alice_key) >= required_bits:
            encrypted = encrypt_message(
                SECURE_MESSAGE,
                alice_key,
            )

            decrypted = decrypt_message(
                encrypted,
                bob_key,
            )

            print(f"Original message : {SECURE_MESSAGE}")
            print(f"Encrypted message: {encrypted}")
            print(f"Decrypted message: {decrypted}")
            print("OTP verification: Successful")
        else:
            print("OTP demonstration: Insufficient key length.")
    else:
        print("OTP demonstration: Key rejected or keys do not match.")


if __name__ == "__main__":
    main()
