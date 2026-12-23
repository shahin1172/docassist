import math

probabilities = [0.70, 0.20, 0.10]

temperatures = [0.2, 1.0, 2.0]

for temperature in temperatures:
    adjusted = [
        p ** (1 / temperature)
        for p in probabilities
    ]

    total = sum(adjusted)

    final_probabilities = [
        p / total
        for p in adjusted
    ]

    print(f"\nTemperature: {temperature}")

    for name, probability in zip(["A", "B", "C"], final_probabilities):
        print(f"{name}: {probability:.2%}")