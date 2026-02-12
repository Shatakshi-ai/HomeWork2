def largest_element(arr):
    mx = arr[0]
    for x in arr:
        if x > mx:
            mx = x
    return mx


arr = list(map(int, input("Enter array elements: ").split()))
print("Largest element =", largest_element(arr))
