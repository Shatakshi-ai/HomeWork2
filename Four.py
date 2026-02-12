def union_arrays(a, b):
    return list(set(a) | set(b))


a = list(map(int, input("Enter array A: ").split()))
b = list(map(int, input("Enter array B: ").split()))

print("Union =", union_arrays(a, b))
