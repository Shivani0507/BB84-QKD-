import numpy as np


def sift_key(
    alice_bits: np.ndarray,
    alice_bases: np.ndarray,
    bob_bases: np.ndarray,
    bob_bits: np.ndarray,
    sample_fraction: float = 0.25,
    seed: int | None = None,
) -> tuple[np.ndarray, np.ndarray, float]:

    if not (
        len(alice_bits)
        == len(alice_bases)
        == len(bob_bases)
        == len(bob_bits)
    ):
        raise ValueError("All input arrays must have the same length.")

    if not 0.0 < sample_fraction <= 1.0:
        raise ValueError("Sample fraction must be between 0 and 1.")

    matching_bases = alice_bases == bob_bases

    alice_sifted = alice_bits[matching_bases]
    bob_sifted = bob_bits[matching_bases]

    if len(alice_sifted) == 0:
        return alice_sifted, bob_sifted, 0.0

    rng = np.random.default_rng(seed)

    sample_size = max(
        1,
        int(np.ceil(len(alice_sifted) * sample_fraction))
    )

    sample_indices = rng.choice(
        len(alice_sifted),
        size=sample_size,
        replace=False,
    )

    sample_mask = np.zeros(len(alice_sifted), dtype=bool)
    sample_mask[sample_indices] = True

    qber = float(
        np.mean(
            alice_sifted[sample_mask]
            != bob_sifted[sample_mask]
        )
    )

    alice_final_key = alice_sifted[~sample_mask]
    bob_final_key = bob_sifted[~sample_mask]

    return alice_final_key, bob_final_key, qber