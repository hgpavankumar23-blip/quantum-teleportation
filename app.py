
import streamlit as st
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

st.set_page_config(page_title="Quantum Teleportation", page_icon="⚛️")

st.title("⚛️ Quantum Teleportation Simulator")
st.write("**Project by Pavan Kumar**")
st.markdown("Demonstration of quantum teleportation using Python and Qiskit.")

theta = st.slider("Input state θ", 0.0, 3.14159, 1.0472)
phi = st.slider("Input state φ", 0.0, 6.28318, 0.7854)
shots = st.slider("Number of shots", 100, 5000, 2048, 100)

if st.button("Run Quantum Teleportation", type="primary"):
    qc = QuantumCircuit(3, 3)

    # Prepare input state
    qc.ry(theta, 0)
    qc.rz(phi, 0)

    # Create Bell pair
    qc.h(1)
    qc.cx(1, 2)

    # Alice's Bell measurement
    qc.cx(0, 1)
    qc.h(0)
    qc.measure(0, 0)
    qc.measure(1, 1)

    # Bob's corrections
    with qc.if_test((qc.clbits[1], 1)):
        qc.x(2)
    with qc.if_test((qc.clbits[0], 1)):
        qc.z(2)

    # Measure Bob's qubit
    qc.measure(2, 2)

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)

    with st.spinner("Running quantum simulation..."):
        result = simulator.run(compiled, shots=shots).result()

    counts = result.get_counts()

    st.success("Simulation completed!")
    st.subheader("Measurement Results")
    st.write(counts)
    st.bar_chart(counts)

    st.subheader("Quantum Circuit")
    st.code(str(qc.draw(output="text")))

    st.info(
        "This is a software simulation. Bob's single Z-basis "
        "measurement is illustrative and does not independently "
        "verify an arbitrary quantum state."
    )
