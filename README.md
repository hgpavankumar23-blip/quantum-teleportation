# Quantum Teleportation Simulator (Qiskit)

**Project owner:** Pavan Kumar  
**Domain:** Quantum Information and Quantum Communication

## Overview
This project demonstrates the quantum teleportation protocol using Python and Qiskit. It prepares an example one-qubit input state, creates an entangled Bell pair, performs Alice's Bell-basis measurement, applies classically controlled corrections at Bob's side, and measures Bob's qubit.

Quantum teleportation transfers a quantum state using shared entanglement and two classical bits. It does not transport matter and cannot be used for faster-than-light communication.

## Project files
- `main.py` — complete circuit construction and simulator execution
- `requirements.txt` — Python dependencies

## Requirements
- Python 3.10 or later
- Internet connection for installing packages

## Installation (Windows Anaconda Prompt or CMD)
```bash
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run
```bash
python main.py
```

Change the number of shots and input-state angles:
```bash
python main.py --shots 4096 --theta 1.0471975512 --phi 0.7853981634
```

## Circuit outline
1. Prepare the input state on qubit 0 using RY and RZ rotations.
2. Create an entangled Bell pair between qubits 1 and 2.
3. Alice applies CNOT and Hadamard gates and measures qubits 0 and 1.
4. Bob applies conditional X and Z corrections using Alice's two classical bits.
5. Bob measures qubit 2 for a sample output.

## Important limitations
- This is a classical software simulation using Qiskit Aer, not a physical quantum communication experiment.
- The final Z-basis measurement is only a simple demonstration output. It does not by itself prove that an arbitrary unknown state was perfectly teleported.
- A full state-fidelity verification should use an ideal statevector/density-matrix workflow and must account for subsystem ordering and classical feed-forward.
- Simulator results are not evidence of a real quantum network or faster-than-light communication.

## GitHub upload
Create a **new empty repository** on the GitHub account you want to use. Do not add a README or .gitignore on GitHub if you are uploading this folder as-is.

Then open a terminal in this extracted project folder and run:
```bash
git init
git add .
git commit -m "Add quantum teleportation simulator"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the URL with the exact URL of your new repository. Never share your GitHub password or personal access token in chat.
