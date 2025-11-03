def get_combinations(items, r):
    items = list(items)
    result = []

    def combine(start=0, combo=None):
        if combo is None:
            combo = []
        if len(combo) == r:
            result.append(combo[:])
            return
        for i in range(start, len(items)):
            combo.append(items[i])
            combine(i + 1, combo)
            combo.pop()

    combine()
    return result


nums = [1, 2, 3, 4]
r = 2
print(f"All {r}-combinations of", nums, ":")
for c in get_combinations(nums, r):
    print(c)

chars = ['a', 'b', 'c']
print("\nCombinations of", chars, "taken 2 at a time:")
for c in get_combinations(chars, 2):
    print(c)
