import numpy as np


def sift_key(
    alice_bits: np.ndarray,
    alice_bases: np.ndarray,
    bob_bases: np.ndarray,
    bob_bits: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, float]:

    if not (
        len(alice_bits)
        == len(alice_bases)
        == len(bob_bases)
        == len(bob_bits)
    ):
        raise ValueError("All input arrays must have the same length.")

    matching_bases = alice_bases == bob_bases

    alice_key = alice_bits[matching_bases]
    bob_key = bob_bits[matching_bases]

    if len(alice_key) == 0:
        qber = 0.0
    else:
        qber = float(np.mean(alice_key != bob_key))

    return alice_key, bob_key, qber