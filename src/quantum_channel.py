import numpy as np
from qiskit import QuantumCircuit

from src.eavesdropper import Eve


class QuantumChannel:
    """Transfers quantum circuits with optional eavesdropping."""

    def __init__(self, seed: int | None = None):
        self.rng = np.random.default_rng(seed)
        self.eve = Eve(seed=seed)

    def transmit(
        self,
        circuits: list[QuantumCircuit],
        intercept_probability: float = 0.0,
    ) -> list[QuantumCircuit]:

        if not 0.0 <= intercept_probability <= 1.0:
            raise ValueError(
                "Intercept probability must be between 0 and 1."
            )

        received = [circuit.copy() for circuit in circuits]

        intercepted_indices = [
            i for i in range(len(circuits))
            if self.rng.random() < intercept_probability
        ]

        intercepted_circuits = [
            circuits[i] for i in intercepted_indices
        ]

        resent_circuits = self.eve.intercept_resend_many(
            intercepted_circuits
        )

        for index, circuit in zip(
            intercepted_indices, resent_circuits
        ):
            received[index] = circuit

        return received