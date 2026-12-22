
import numpy as np
from qiskit import QuantumCircuit


class Alice:
    """Prepares quantum states for the BB84 protocol."""

    def __init__(self, num_bits: int, seed: int | None = None):
        if num_bits <= 0:
            raise ValueError("Number of bits must be positive.")

        self.num_bits = num_bits
        self.rng = np.random.default_rng(seed)

        self.bits = self.rng.integers(0, 2, size=num_bits)
        self.bases = self.rng.integers(0, 2, size=num_bits)

    def prepare_qubit(self, bit: int, basis: int) -> QuantumCircuit:
        """Encode one bit in the Z or X basis."""

        circuit = QuantumCircuit(1, 1)

        if bit == 1:
            circuit.x(0)

        if basis == 1:
            circuit.h(0)

        return circuit

    def prepare_all_qubits(self) -> list[QuantumCircuit]:
        """Prepare one quantum circuit for each bit."""

        return [
            self.prepare_qubit(int(bit), int(basis))
            for bit, basis in zip(self.bits, self.bases)
        ]
