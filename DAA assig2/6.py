# Generate all combinations (no itertools)
def get_combinations(items):
    combos = []
    def helper(start=0, path=None):
        if path is None:
            path = []
        combos.append(path[:])
        for i in range(start, len(items)):
            path.append(items[i])
            helper(i + 1, path)
            path.pop()
    helper()
    return combos


# Knapsack (Brute Force with combinations)
weights = [2, 1, 3, 2, 1, 4]
values  = [12, 10, 20, 15, 7, 25]
capacity = 7

items = list(range(len(weights)))
max_value = 0
best_combo = []

for combo in get_combinations(items):
    w = sum(weights[i] for i in combo)
    v = sum(values[i] for i in combo)
    if w <= capacity and v > max_value:
        max_value, best_combo = v, combo

print("Best Combination (indices):", best_combo)
print("Items included:", [i + 1 for i in best_combo])
print("Maximum Value:", max_value)
