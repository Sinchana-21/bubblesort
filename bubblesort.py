def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        # Track if any swap happens
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no swaps, the list is already sorted
        if not swapped:
            break
    return arr


# Example usage
data = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(data))
