def find_min_max(arr):
    mn = arr[0]
    mx = arr[0]

    for x in arr:
        if x < mn:
            mn = x
        if x > mx:
            mx = x

    return mn, mx


arr = list(map(int, input("Enter array elements: ").split()))
mn, mx = find_min_max(arr)

print("Minimum =", mn)
print("Maximum =", mx)
