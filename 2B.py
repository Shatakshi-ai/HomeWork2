def max_subarray_sum(arr):
    max_ending = arr[0]
    max_so_far = arr[0]

    for i in range(1, len(arr)):
        max_ending = max(arr[i], max_ending + arr[i])
        max_so_far = max(max_so_far, max_ending)

    return max_so_far


arr = list(map(int, input("Enter array elements: ").split()))
print("Maximum subarray sum =", max_subarray_sum(arr))
