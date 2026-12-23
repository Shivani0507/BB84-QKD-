
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

from src.hardware_noise import create_noisy_simulator


class Bob:
    """Measures quantum states received from Alice."""

    def __init__(
        self,
        num_bits: int,
        seed: int | None = None,
        noisy: bool = False,
        depolarizing_probability: float = 0.02,
        readout_error_probability: float = 0.02,
    ):
        self.num_bits = num_bits
        self.rng = np.random.default_rng(seed)
        self.bases = self.rng.integers(0, 2, size=num_bits)

        self.noisy = noisy

        if noisy:
            self.simulator = create_noisy_simulator(
                depolarizing_probability,
                readout_error_probability,
            )
        else:
            self.simulator = AerSimulator()

    def measure_qubit(self, circuit: QuantumCircuit, basis: int) -> int:
        measured = circuit.copy()

        if basis == 1:
            measured.h(0)

        measured.measure(0, 0)

        compiled = transpile(measured, self.simulator)
        result = self.simulator.run(compiled, shots=1).result()

        return int(next(iter(result.get_counts())))

    def measure_all(self, circuits: list[QuantumCircuit]) -> np.ndarray:
        if len(circuits) != self.num_bits:
            raise ValueError("Number of circuits does not match num_bits.")

        measured_circuits = []

        for circuit, basis in zip(circuits, self.bases):
            measured = circuit.copy()

            if basis == 1:
                measured.h(0)

            measured.measure(0, 0)
            measured_circuits.append(measured)

        compiled = transpile(measured_circuits, self.simulator)
        result = self.simulator.run(compiled, shots=1).result()

        return np.array([
            int(next(iter(result.get_counts(i))))
            for i in range(self.num_bits)
        ])
