
import random
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


# --------------------------------
# 1. Initialize Quantum Simulator
# --------------------------------

simulator = AerSimulator()

print("====================================")
print(" QUANTUM COIN FLIP / RANDOM GENERATOR")
print("====================================")


# --------------------------------
# 2. Create Quantum Coin Flip
# --------------------------------

print("\n1. QUANTUM COIN FLIP")

# Create 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Apply Hadamard gate
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

print("\nQuantum Circuit:")
print(qc.draw())


# --------------------------------
# 3. Generate 1000 Random Bits
# --------------------------------

print("\n2. GENERATING RANDOM BITS")

shots = 1000

compiled_circuit = transpile(qc, simulator)

job = simulator.run(compiled_circuit, shots=shots)

result = job.result()

counts = result.get_counts()

print("\nRandom Bit Counts:")
print("Number of 0s:", counts.get('0', 0))
print("Number of 1s:", counts.get('1', 0))

print("\nProbability Distribution:")

zero_probability = counts.get('0', 0) / shots
one_probability = counts.get('1', 0) / shots

print("Probability of 0:", round(zero_probability * 100, 2), "%")
print("Probability of 1:", round(one_probability * 100, 2), "%")


# --------------------------------
# 4. Generate a 4-Bit Random Number
# --------------------------------

print("\n3. FOUR-BIT RANDOM NUMBER")

# Create 4 qubits and 4 classical bits
qc4 = QuantumCircuit(4, 4)

# Apply Hadamard gate to all qubits
for i in range(4):
    qc4.h(i)

# Measure all qubits
qc4.measure(range(4), range(4))

print("\nFour-Qubit Circuit:")
print(qc4.draw())

# Execute circuit
compiled4 = transpile(qc4, simulator)

job4 = simulator.run(compiled4, shots=1)

result4 = job4.result()

counts4 = result4.get_counts()

# Get generated bitstring
bitstring = list(counts4.keys())[0]

# Convert binary to decimal
decimal_number = int(bitstring, 2)

print("\nGenerated Binary Number:", bitstring)
print("Generated Decimal Number:", decimal_number)


# --------------------------------
# 5. Generate Multiple Random Numbers
# --------------------------------

print("\n4. GENERATING MULTIPLE RANDOM NUMBERS")

job5 = simulator.run(compiled4, shots=10)

result5 = job5.result()

counts5 = result5.get_counts()

print("\nRandom 4-bit Numbers:")

for binary, count in counts5.items():
    decimal = int(binary, 2)

    print("Binary:", binary,
          "| Decimal:", decimal,
          "| Occurrences:", count)


# --------------------------------
# 6. Display Bar Chart
# --------------------------------

print("\n5. DISPLAYING RANDOM BIT CHART")

labels = ['0', '1']

values = [
    counts.get('0', 0),
    counts.get('1', 0)
]

plt.bar(labels, values)

plt.title("Quantum Coin Flip Results")
plt.xlabel("Random Bit")
plt.ylabel("Number of Occurrences")

plt.show()


# --------------------------------
# 7. Final Output
# --------------------------------

print("\n====================================")
print(" PROJECT EXECUTED SUCCESSFULLY!")
print("====================================")
