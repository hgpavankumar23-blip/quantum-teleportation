import argparse
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def build_teleportation_circuit(theta=np.pi / 3, phi=np.pi / 4):
    """
    Three-qubit BB84-style teleportation demonstration:
    q0 = input state, q1 = Alice's entangled qubit, q2 = Bob's qubit.
    Classical bits 0 and 1 store Alice's Bell-measurement outcomes.
    """
    qc = QuantumCircuit(3, 3)

    # Prepare an example input state:
    # |psi> = cos(theta/2)|0> + exp(i*phi)sin(theta/2)|1>
    qc.ry(theta, 0)
    qc.rz(phi, 0)

    # Create a Bell pair shared by Alice (q1) and Bob (q2)
    qc.h(1)
    qc.cx(1, 2)

    # Alice's Bell-basis measurement
    qc.cx(0, 1)
    qc.h(0)
    qc.measure(0, 0)
    qc.measure(1, 1)

    # Bob's classically controlled corrections
    with qc.if_test((qc.clbits[1], 1)):
        qc.x(2)
    with qc.if_test((qc.clbits[0], 1)):
        qc.z(2)

    # Measure Bob's corrected qubit for a demonstration output
    qc.measure(2, 2)
    return qc


def run(shots=2048, theta=np.pi / 3, phi=np.pi / 4):
    circuit = build_teleportation_circuit(theta, phi)
    simulator = AerSimulator()
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=shots).result()
    counts = result.get_counts()
    return circuit, counts


def main():
    parser = argparse.ArgumentParser(
        description="Qiskit quantum teleportation protocol simulator"
    )
    parser.add_argument("--shots", type=int, default=2048)
    parser.add_argument("--theta", type=float, default=float(np.pi / 3))
    parser.add_argument("--phi", type=float, default=float(np.pi / 4))
    args = parser.parse_args()

    if args.shots < 1:
        raise ValueError("--shots must be at least 1")

    circuit, counts = run(args.shots, args.theta, args.phi)
    print("\nQUANTUM TELEPORTATION SIMULATOR")
    print("=" * 36)
    print("\nCircuit:")
    print(circuit.draw())
    print("\nMeasurement counts:")
    print(counts)
    print(
        "\nClassical bit order in displayed counts is typically c2 c1 c0. "
        "c0 and c1 are Alice's Bell-measurement outcomes; c2 is Bob's "
        "final computational-basis measurement."
    )
    print(
        "\nNote: This is a software simulation. A single Z-basis measurement "
        "does not fully verify an arbitrary quantum state."
    )


if __name__ == "__main__":
    main()
