
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
    ReadoutError,
)


def create_hardware_noise_model(
    depolarizing_probability: float = 0.02,
    readout_error_probability: float = 0.02,
) -> NoiseModel:
    """Create a simulated hardware noise model for BB84."""

    if not 0.0 <= depolarizing_probability <= 1.0:
        raise ValueError("Depolarizing probability must be between 0 and 1.")

    if not 0.0 <= readout_error_probability <= 1.0:
        raise ValueError("Readout error probability must be between 0 and 1.")

    noise_model = NoiseModel()

    # Simulate errors in single-qubit quantum gates.
    gate_error = depolarizing_error(
        depolarizing_probability,
        1,
    )

    noise_model.add_all_qubit_quantum_error(
        gate_error,
        ["h", "x"],
    )

    # Simulate incorrect measurement results.
    readout_error = ReadoutError(
        [
            [
                1 - readout_error_probability,
                readout_error_probability,
            ],
            [
                readout_error_probability,
                1 - readout_error_probability,
            ],
        ]
    )

    noise_model.add_all_qubit_readout_error(readout_error)

    return noise_model


def create_noisy_simulator(
    depolarizing_probability: float = 0.02,
    readout_error_probability: float = 0.02,
) -> AerSimulator:
    """Create an Aer simulator with hardware noise enabled."""

    noise_model = create_hardware_noise_model(
        depolarizing_probability,
        readout_error_probability,
    )

    return AerSimulator(noise_model=noise_model)
