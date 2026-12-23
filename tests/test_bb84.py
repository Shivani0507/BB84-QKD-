
import unittest
import numpy as np

from src.alice import Alice
from src.bob import Bob
from src.quantum_channel import QuantumChannel
from src.key_sifting import sift_key
from src.security_analysis import SecurityAnalysis


class TestBB84(unittest.TestCase):

    def test_alice_rejects_zero_bits(self):
        with self.assertRaises(ValueError):
            Alice(0)

    def test_key_sifting_with_matching_bases(self):
        alice_bits = np.array([0, 1, 1, 0])
        alice_bases = np.array([0, 1, 0, 1])
        bob_bases = np.array([0, 1, 1, 1])
        bob_bits = np.array([0, 1, 0, 0])

        alice_key, bob_key, qber = sift_key(
            alice_bits, alice_bases, bob_bases, bob_bits
        )

        self.assertEqual(len(alice_key), 2)
        self.assertEqual(len(bob_key), 2)
        np.testing.assert_array_equal(alice_key, bob_key)
        self.assertEqual(qber, 0.0)

    def test_key_sifting_rejects_different_array_lengths(self):
        with self.assertRaises(ValueError):
            sift_key(
                np.array([0, 1]),
                np.array([0, 1]),
                np.array([0]),
                np.array([0, 1]),
            )

    def test_security_analysis_detects_high_qber(self):
        analysis = SecurityAnalysis(threshold=0.11)
        report = analysis.evaluate(0.25)

        self.assertEqual(report["qber"], 0.25)
        self.assertEqual(
            report["status"],
           "INTRUSION - Key rejected",
        )

    def test_security_analysis_rejects_invalid_qber(self):
        analysis = SecurityAnalysis()

        with self.assertRaises(ValueError):
            analysis.evaluate(1.5)

    def test_channel_rejects_invalid_interception_probability(self):
        channel = QuantumChannel(seed=10)

        with self.assertRaises(ValueError):
            channel.transmit([], intercept_probability=1.5)

    def test_bb84_without_eavesdropping(self):
        alice = Alice(200, seed=42)
        channel = QuantumChannel(seed=43)

        received = channel.transmit(
            alice.prepare_all_qubits(),
            intercept_probability=0.0,
        )

        bob = Bob(200, seed=44)
        bob_bits = bob.measure_all(received)

        alice_key, bob_key, qber = sift_key(
            alice.bits,
            alice.bases,
            bob.bases,
            bob_bits,
        )

        self.assertGreater(len(alice_key), 0)
        self.assertEqual(qber, 0.0)
        np.testing.assert_array_equal(alice_key, bob_key)

    def test_bb84_with_full_eavesdropping(self):
        alice = Alice(1000, seed=42)
        channel = QuantumChannel(seed=43)

        received = channel.transmit(
            alice.prepare_all_qubits(),
            intercept_probability=1.0,
        )

        bob = Bob(1000, seed=44)
        bob_bits = bob.measure_all(received)

        _, _, qber = sift_key(
            alice.bits,
            alice.bases,
            bob.bases,
            bob_bits,
        )

        self.assertGreater(qber, 0.11)


if __name__ == "__main__":
    unittest.main()
