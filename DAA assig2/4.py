from itertools import permutations

# Distance matrix (A, B, C, D, E)
dist = [
    [0, 2, 9, 10, 7],
    [1, 0, 6, 4, 3],
    [15, 7, 0, 8, 9],
    [6, 3, 12, 0, 11],
    [10, 4, 8, 9, 0]
]

cities = range(1, 5)  # B, C, D, E
best_cost = float('inf')
best_path = []

for path in permutations(cities):
    route = [0] + list(path) + [0]  # Start and end at A
    cost = sum(dist[route[i]][route[i + 1]] for i in range(len(route) - 1))
    if cost < best_cost:
        best_cost = cost
        best_path = route

names = ['A', 'B', 'C', 'D', 'E']
print("Shortest Path:", " -> ".join(names[i] for i in best_path))
print("Minimum Cost:", best_cost)
