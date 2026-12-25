# BB84 Quantum Key Distribution and Eavesdropper Detection

## Project Overview

This project implements a simulation of the **BB84 Quantum Key Distribution (QKD) protocol** using Python and Qiskit. It demonstrates how two parties, Alice and Bob, can establish a shared secret key using quantum states and how an eavesdropping attempt by Eve can be detected through the Quantum Bit Error Rate (QBER).

The project also incorporates public sample verification, hardware noise simulation, security analysis, and One-Time Pad (OTP) encryption to demonstrate important concepts in quantum communication and cryptography.

## Objectives

- Simulate quantum bit preparation by Alice.
- Simulate quantum transmission through a quantum channel.
- Implement Bob's measurement using randomly selected quantum bases.
- Demonstrate the intercept-resend eavesdropping attack.
- Perform basis reconciliation and key sifting.
- Verify a sample of the sifted key and calculate QBER.
- Detect potential eavesdropping using a security threshold.
- Simulate hardware noise using Qiskit Aer.
- Demonstrate secure message encryption and decryption using the One-Time Pad.
- Analyze the relationship between Eve's interception probability and QBER.

## Quantum Computing Concepts Used

### 1. Qubits

A qubit is the basic unit of quantum information. Unlike a classical bit, which represents either 0 or 1, a qubit can exist in a superposition of quantum states.

### 2. Quantum Gates

The project uses the following quantum gates:

- **X Gate:** Flips the quantum bit.
- **Hadamard (H) Gate:** Creates a superposition and changes between the computational and diagonal bases.

### 3. Measurement

Quantum measurement converts a quantum state into a classical result. The measurement outcome depends on the basis selected by Bob.

### 4. BB84 Protocol

The BB84 protocol uses two bases:

- **Z Basis:** Computational basis.
- **X Basis:** Diagonal basis.

Alice prepares quantum states using randomly selected bits and bases. Bob independently selects measurement bases. They compare their bases publicly and retain only the bits for which their bases match.

### 5. Quantum Bit Error Rate (QBER)

QBER measures the proportion of errors in the publicly verified sample.

A security threshold of 11% is used as an educational benchmark in this simulation. A QBER above this threshold results in rejection of the candidate key.

## Technologies and Tools Used

- Python 3.14
- Qiskit 2.6.3
- Qiskit Aer 0.18.4
- NumPy 2.5.5
- Pandas 3.1.2
- Matplotlib 3.11.2
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
BB84-QKD/
│
├── src/
│   ├── __init__.py
│   ├── alice.py
│   ├── bob.py
│   ├── eavesdropper.py
│   ├── hardware_noise.py
│   ├── key_sifting.py
│   ├── otp.py
│   ├── quantum_channel.py
│   └── security_analysis.py
│
├── experiments/
│   └── run_experiments.py
│
├── charts/
│   ├── generate_charts.py
│   └── qber_vs_eavesdropping.png
│
├── results/
│   ├── experiment_results.csv
│   └── hardware_noise_results.csv
│
├── screenshots/
│   ├── main_simulation.png
│   ├── experiment_results.png
│   ├── otp_demonstration.png
│   └── automated_tests.png
│
├── tests/
│   ├── test_bb84.py
│   └── test_security_features.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Implementation and Methodology

### 1. Alice – Quantum State Preparation

Alice generates random binary bits and randomly selects a basis for each bit. She prepares quantum circuits using the X and Hadamard gates according to the selected bit and basis.

### 2. Quantum Channel

The quantum channel transfers the prepared quantum circuits from Alice to Bob. It supports configurable interception probability to simulate eavesdropping.

### 3. Eve – Eavesdropping Simulation

Eve performs an intercept-resend attack. She randomly selects a measurement basis, measures intercepted quantum states, and prepares replacement states for transmission to Bob.

### 4. Bob – Quantum Measurement

Bob randomly selects measurement bases and measures the received quantum states using Qiskit Aer.

### 5. Key Sifting and Sample Verification

Alice and Bob publicly compare their selected bases and retain only the bits corresponding to matching bases.

A sample containing 25% of the sifted bits is selected for verification. QBER is calculated by comparing Alice's and Bob's sample bits. The sampled bits are then removed from the candidate final key.

### 6. Security Analysis

The calculated QBER is compared against the configured 11% security threshold.

- QBER at or below 11%: Candidate key accepted by the simulation.
- QBER above 11%: Candidate key rejected.

### 7. Hardware Noise Simulation

A simulated hardware noise model is created using Qiskit Aer.

The model includes:

- 2% depolarizing error.
- 2% readout error.

This allows the project to compare ideal quantum transmission with transmission affected by simulated hardware imperfections.

### 8. One-Time Pad Encryption

The project demonstrates One-Time Pad encryption using a binary key generated through a separate ideal BB84 simulation session.

The message is converted into binary form and encrypted using XOR operations. The receiver decrypts the ciphertext using the matching key.

## Experimental Results

The eavesdropping experiment uses 1,000 transmitted bits and 20 trials for each interception probability.

### Eavesdropping Experiment

| Eve Interception Probability | Average Final Key Length | Average QBER |
|---:|---:|---:|
| 0% | 380.15 | 0.00% |
| 25% | 380.15 | 5.77% |
| 50% | 380.15 | 12.30% |
| 75% | 380.15 | 19.74% |
| 100% | 380.15 | 25.27% |

### Hardware Noise Experiment

| Scenario | Eve Interception Probability | Average Final Key Length | Average QBER |
|---|---:|---:|---:|
| No noise | 0% | 380.15 | 0.00% |
| 2% hardware noise | 0% | 380.15 | 1.90% |
| 2% noise + full Eve | 100% | 380.15 | 27.57% |

## QBER Visualization

The project generates a graph showing the relationship between Eve's interception probability and the observed Quantum Bit Error Rate.

The graph includes:

- Eve interception probability on the X-axis.
- Average QBER on the Y-axis.
- Observed QBER values.
- A dashed horizontal security threshold at 11%.

The results show that QBER increases as Eve's interception probability increases.

**Generated chart:** `charts/qber_vs_eavesdropping.png`

## Main Simulation Results

The main simulation demonstrates three scenarios:

| Scenario | QBER | Security Status |
|---|---:|---|
| Full eavesdropping | 24.60% | Key rejected |
| Hardware noise without Eve | 1.48% | Key accepted |
| Hardware noise with full Eve | 22.40% | Key rejected |

### One-Time Pad Demonstration

The project successfully demonstrates message encryption and decryption.

- Original message: `BB84 SECURE`
- Encryption: Binary ciphertext generated using XOR.
- Decryption: Original message successfully recovered.
- OTP verification: Successful.

## Automated Testing

The project includes automated unit tests for the main BB84 implementation and additional security features.

The tests cover:

- Alice's input validation.
- BB84 transmission without eavesdropping.
- BB84 transmission with full eavesdropping.
- Quantum channel interception probability validation.
- Key sifting and matching bases.
- Sample verification and QBER calculation.
- Invalid sample fraction handling.
- Security threshold evaluation.
- Hardware noise model creation.
- Noisy simulator creation.
- One-Time Pad encryption and decryption.
- Invalid ciphertext and insufficient key handling.

**Test command:**

```bash
python -m unittest discover -s tests -v
```

**Latest test result:** 19 tests passed successfully.

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shivani0507/BB84-QKD-.git
```

### Step 2: Navigate to the Project Folder

```bash
cd BB84-QKD-
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Main Simulation

```bash
python main.py
```

### Step 7: Run Experiments

```bash
python experiments\run_experiments.py
```

This generates both eavesdropping and hardware noise experiment results.

### Step 8: Generate the QBER Chart

```bash
python charts\generate_charts.py
```

### Step 9: Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Observations

- Alice and Bob successfully establish matching candidate keys when their measurement bases match and no errors are introduced.
- Eavesdropping introduces detectable errors into the quantum transmission.
- QBER increases with Eve's interception probability.
- Simulated hardware noise introduces errors even when Eve is absent.
- The security threshold helps distinguish low-error transmission from potentially compromised transmission.
- The OTP demonstration successfully encrypts and decrypts a message using matching binary keys.

## Challenges and Limitations

- Quantum measurement changes the state being measured, which makes intercept-resend attacks detectable.
- Random basis selection creates differences between the transmitted bit count and the final candidate key length.
- Hardware noise introduces errors that must be considered during security analysis.
- QBER is estimated using a finite sample and may vary between simulation runs.
- The project is an educational simulation and does not implement a complete production-ready QKD system.
- Full quantum key reconciliation, error correction, and privacy amplification are not implemented.
- The 11% threshold is used as a simplified educational benchmark, not a complete security guarantee.

## Conclusion

This project demonstrates the working principles of the BB84 Quantum Key Distribution protocol using Qiskit. It successfully simulates quantum state preparation, transmission, measurement, key sifting, eavesdropping detection, and hardware noise.

The experimental results demonstrate that increasing Eve's interception probability increases the observed QBER. The project also demonstrates One-Time Pad encryption and decryption using a shared candidate key.

Overall, the implementation provides a practical introduction to quantum cryptography, quantum circuit simulation, and eavesdropping detection.

## Author

**Shivani N.**  
B.E. Computer Science and Engineering  
Rajalakshmi Institute of Technology
