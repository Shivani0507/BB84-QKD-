import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


class Eve:
    """Simulates an intercept-resend eavesdropping attack."""

    def __init__(self, seed: int | None = None):
        self.rng = np.random.default_rng(seed)
        self.simulator = AerSimulator()

    def intercept_resend(
        self, circuit: QuantumCircuit, intercept: bool = True
    ) -> QuantumCircuit:

        if not intercept:
            return circuit.copy()

        eve_basis = int(self.rng.integers(0, 2))

        measured = circuit.copy()

        if eve_basis == 1:
            measured.h(0)

        measured.measure(0, 0)

        compiled = transpile(measured, self.simulator)
        result = self.simulator.run(compiled, shots=1).result()

        eve_bit = int(next(iter(result.get_counts())))

        resent = QuantumCircuit(1, 1)

        if eve_bit == 1:
            resent.x(0)

        if eve_basis == 1:
            resent.h(0)

        return resent

    def intercept_resend_many(
        self, circuits: list[QuantumCircuit]
    ) -> list[QuantumCircuit]:

        if not circuits:
            return []

        eve_bases = self.rng.integers(0, 2, size=len(circuits))
        measured_circuits = []

        for circuit, basis in zip(circuits, eve_bases):
            measured = circuit.copy()

            if basis == 1:
                measured.h(0)

            measured.measure(0, 0)
            measured_circuits.append(measured)

        compiled = transpile(measured_circuits, self.simulator)
        result = self.simulator.run(compiled, shots=1).result()

        resent_circuits = []

        for index, basis in enumerate(eve_bases):
            eve_bit = int(next(iter(result.get_counts(index))))

            resent = QuantumCircuit(1, 1)

            if eve_bit == 1:
                resent.x(0)

            if basis == 1:
                resent.h(0)

            resent_circuits.append(resent)

        return resent_circuits