probabilities = {
    "A": 0.50,
    "B": 0.25,
    "C": 0.15,
    "D": 0.10
}

top_p_values = [1.0, 0.75, 0.50]

for top_p in top_p_values:
    selected = []
    cumulative_probability = 0

    for name, probability in probabilities.items():
        selected.append((name, probability))
        cumulative_probability += probability

        if cumulative_probability >= top_p:
            break

    selected_total = sum(p for _, p in selected)

    print(f"\nTop-p: {top_p}")

    for name, probability in selected:
        normalized = probability / selected_total
        print(f"{name}: {normalized:.2%}")