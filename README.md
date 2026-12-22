# BB84 Quantum Key Distribution and Eavesdropper Detection

## Project Overview

This project implements a simulation of the BB84 Quantum Key Distribution (QKD) protocol using Qiskit. It demonstrates how two parties, Alice and Bob, can establish a shared secret key using quantum states and how an eavesdropping attempt by Eve can be detected through the Quantum Bit Error Rate (QBER).

## Objectives

- Simulate quantum bit preparation by Alice.
- Simulate quantum transmission through a channel.
- Implement Bob's measurement using randomly selected bases.
- Perform key sifting using matching measurement bases.
- Simulate an intercept-resend eavesdropping attack.
- Calculate QBER and evaluate the security status.
- Analyse how different eavesdropping probabilities affect QBER.

## Tools and Technologies

- Python 3.14
- Qiskit 2.6.3
- Qiskit Aer 0.18.4
- NumPy 2.5.5
- Pandas 3.1.2
- Matplotlib 3.11.2
- Visual Studio Code

## Project Structure

```text
BB84-QKD/
├── src/
│   ├── alice.py
│   ├── bob.py
│   ├── eavesdropper.py
│   ├── key_sifting.py
│   ├── quantum_channel.py
│   ├── security_analysis.py
│   └── __init__.py
├── experiments/
│   └── run_experiments.py
├── results/
│   └── experiment_results.csv
├── charts/
│   ├── generate_charts.py
│   └── qber_vs_eavesdropping.png
├── screenshots/
│   ├── main_simulation.png
│   ├── experiment_results.png
│   ├── qber_chart.png
│   └── automated_tests.png
├── tests/
│   └── test_bb84.py
├── main.py
├── requirements.txt
└── README.md
```

## Implementation Modules

| File | Description |
|---|---|
| `alice.py` | Generates random bits and bases and prepares quantum circuits. |
| `bob.py` | Generates measurement bases and measures received quantum states. |
| `eavesdropper.py` | Simulates an intercept-resend attack by Eve. |
| `quantum_channel.py` | Transfers quantum circuits and applies the configured interception probability. |
| `key_sifting.py` | Retains bits measured using matching bases and calculates QBER. |
| `security_analysis.py` | Evaluates QBER against the configured security threshold. |
| `run_experiments.py` | Runs experiments at different eavesdropping probabilities and records average results. |
| `generate_charts.py` | Generates a QBER versus eavesdropping probability chart. |
| `test_bb84.py` | Contains automated unit and simulation tests for the BB84 implementation. |
| `main.py` | Runs the main BB84 simulation and displays its security analysis. |

## How to Run the Project

### 1. Activate the virtual environment

```cmd
.venv\Scripts\activate
```

### 2. Install dependencies

```cmd
pip install -r requirements.txt
```

### 3. Run the main simulation

```cmd
python main.py
```

### 4. Run the experiments

```cmd
python experiments\run_experiments.py
```

### 5. Generate the analysis chart

```cmd
python charts\generate_charts.py
```

### 6. Run automated tests

```cmd
python -m unittest discover -s tests -v
```

## Experimental Configuration

- Number of transmitted bits: 1000
- Number of trials per interception probability: 10
- Eavesdropping probabilities: 0%, 25%, 50%, 75%, and 100%
- Security threshold used in the simulation: 11%

## Experimental Results

The experiment records the average sifted key length and average QBER for each eavesdropping probability. The following values are from the latest successful experiment run.

| Eve Interception Probability | Average Sifted Key Length | Average QBER |
|---:|---:|---:|
| 0% | 505.7 | 0.0000 |
| 25% | 505.7 | 0.0645 |
| 50% | 505.7 | 0.1240 |
| 75% | 505.7 | 0.1879 |
| 100% | 505.7 | 0.2552 |

The results show that QBER increases as the eavesdropping probability increases. With no eavesdropping, the observed QBER is zero. At full interception, the QBER approaches the expected 25% error rate associated with an ideal intercept-resend attack.

## Security Analysis

The simulation uses an 11% QBER threshold as an educational benchmark.

- QBER at or below the threshold: No significant eavesdropping detected.
- QBER above the threshold: Potential eavesdropping detected.

This threshold-based evaluation is a simplified demonstration and is not a complete quantum cryptographic security proof.

## Automated Testing

The project includes eight automated tests covering:

- Invalid input handling in Alice's bit preparation.
- Correct key sifting with matching bases.
- Detection of mismatched input array lengths.
- Security analysis for high QBER.
- Invalid QBER handling.
- Invalid channel interception probability.
- BB84 communication without eavesdropping.
- BB84 communication under full eavesdropping.

**Latest test result:** 8 tests passed successfully.

## Screenshots

The `screenshots/` directory contains genuine screenshots of the following project outputs:

1. Main BB84 simulation output.
2. Experimental results table.
3. QBER versus eavesdropping probability chart.
4. Automated test execution results.

## Limitations

- The project uses a simulated quantum environment rather than physical quantum hardware.
- The implementation focuses on the intercept-resend attack.
- Error correction and privacy amplification are not implemented.
- The security evaluation uses a simplified QBER threshold.

## Conclusion

The project demonstrates the working principles of the BB84 Quantum Key Distribution protocol and the effect of an intercept-resend attack on communication security. The experimental results show that increasing the eavesdropping probability increases the Quantum Bit Error Rate, helping identify potential security threats in quantum communication.