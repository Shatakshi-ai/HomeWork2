def two_sum(nums, target):
    seen = {}  # value -> index

    for i, x in enumerate(nums):
        need = target - x

        if need in seen:
            return [seen[need], i]

        seen[x] = i

    return []


nums = list(map(int, input("Enter array: ").split()))
target = int(input("Enter target sum: "))

print("Two sum indices =", two_sum(nums, target))
