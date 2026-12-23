
import unittest

import numpy as np
from qiskit_aer import AerSimulator

from src.key_sifting import sift_key
from src.security_analysis import SecurityAnalysis
from src.hardware_noise import (
    create_hardware_noise_model,
    create_noisy_simulator,
)
from src.otp import encrypt_message, decrypt_message


class TestKeyVerification(unittest.TestCase):

    def test_sample_bits_are_removed_from_final_key(self):
        alice_bits = np.array([0, 1, 1, 0, 1, 0, 0, 1])
        alice_bases = np.zeros(8, dtype=int)
        bob_bases = np.zeros(8, dtype=int)
        bob_bits = alice_bits.copy()

        alice_key, bob_key, qber = sift_key(
            alice_bits,
            alice_bases,
            bob_bases,
            bob_bits,
            sample_fraction=0.25,
            seed=42,
        )

        self.assertEqual(len(alice_key), 6)
        self.assertEqual(len(bob_key), 6)
        self.assertTrue(np.array_equal(alice_key, bob_key))
        self.assertEqual(qber, 0.0)

    def test_qber_detects_sample_mismatches(self):
        alice_bits = np.zeros(8, dtype=int)
        bob_bits = np.array([1, 1, 0, 0, 0, 0, 0, 0])
        bases = np.zeros(8, dtype=int)

        _, _, qber = sift_key(
            alice_bits,
            bases,
            bases,
            bob_bits,
            sample_fraction=0.5,
            seed=42,
        )

        self.assertGreater(qber, 0.0)
        self.assertLessEqual(qber, 1.0)

    def test_invalid_sample_fraction_is_rejected(self):
        with self.assertRaises(ValueError):
            sift_key(
                np.array([0, 1]),
                np.array([0, 0]),
                np.array([0, 0]),
                np.array([0, 1]),
                sample_fraction=0,
            )


class TestSecurityAnalysis(unittest.TestCase):

    def setUp(self):
        self.analysis = SecurityAnalysis(threshold=0.11)

    def test_qber_below_threshold_is_accepted(self):
        report = self.analysis.evaluate(0.05)
        self.assertTrue(report["accepted"])

    def test_qber_above_threshold_is_rejected(self):
        report = self.analysis.evaluate(0.25)
        self.assertFalse(report["accepted"])

    def test_threshold_boundary_is_accepted(self):
        report = self.analysis.evaluate(0.11)
        self.assertTrue(report["accepted"])


class TestHardwareNoise(unittest.TestCase):

    def test_noise_model_creation(self):
        noise_model = create_hardware_noise_model()
        self.assertIsNotNone(noise_model)

    def test_noisy_simulator_creation(self):
        simulator = create_noisy_simulator()
        self.assertIsInstance(simulator, AerSimulator)


class TestOneTimePad(unittest.TestCase):

    def test_encryption_and_decryption(self):
        message = "BB84 SECURE"

        key = np.random.default_rng(42).integers(
            0,
            2,
            size=len(message.encode("utf-8")) * 8,
        )

        encrypted = encrypt_message(message, key)
        decrypted = decrypt_message(encrypted, key)

        self.assertNotEqual(encrypted, message)
        self.assertEqual(decrypted, message)

    def test_short_key_is_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("BB84", np.array([0, 1, 0]))

    def test_invalid_ciphertext_is_rejected(self):
        with self.assertRaises(ValueError):
            decrypt_message("102010", np.ones(8, dtype=int))


if __name__ == "__main__":
    unittest.main()
