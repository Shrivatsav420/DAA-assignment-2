# Knapsack (Brute Force using Binary Representation)

weights = [2, 1, 3, 2, 1, 4]
values  = [12, 10, 20, 15, 7, 25]
capacity = 7
n = len(weights)

best_value = 0
best_combo = ""

for i in range(1 << n):  # 2^n combinations
    bits = f"{i:0{n}b}"
    w = v = 0

    for j in range(n):
        if bits[j] == '1':
            w += weights[j]
            v += values[j]

    if w <= capacity and v > best_value:
        best_value = v
        best_combo = bits

print("Best combination (binary):", best_combo)
print("Items included:", [j + 1 for j in range(n) if best_combo[j] == '1'])
print("Maximum value:", best_value)
