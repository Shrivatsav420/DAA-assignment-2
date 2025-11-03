def get_permutations(items):
    items = list(items)
    result = []

    def permute(i=0):
        if i == len(items):
            result.append(items[:])
            return
        for j in range(i, len(items)):
            items[i], items[j] = items[j], items[i]
            permute(i + 1)
            items[i], items[j] = items[j], items[i]

    permute()
    return result


nums = [1, 2, 3]
print("Permutations of", nums, ":")
for p in get_permutations(nums):
    print(p)

chars = ['a', 'b', 'c']
print("\nPermutations of", chars, ":")
for p in get_permutations(chars):
    print(p)
