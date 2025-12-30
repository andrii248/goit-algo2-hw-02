def find_min_max(arr, low, high):
    # Base case 1: only one element
    if low == high:
        return arr[low], arr[low]

    # Base case 2: exactly two elements
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        return arr[high], arr[low]

    # Split the range into two halves
    mid = (low + high) // 2

    # Recursive call for the left half
    left_min, left_max = find_min_max(arr, low, mid)

    # Recursive call for the right half
    right_min, right_max = find_min_max(arr, mid + 1, high)

    # Combine results from both halves
    return min(left_min, right_min), max(left_max, right_max)


def find_min_max_wrapper(arr):
    """Wrapper for convenient usage with the whole array."""
    if not arr:
        raise ValueError("Array must not be empty")
    return find_min_max(arr, 0, len(arr) - 1)


# Tests
test1 = [1, 4, 3, -5, -4, 8, 6]
print(find_min_max_wrapper(test1))  # Expected: (-5, 8)

test2 = [64, 34, 25, 12, 22, 11, 90]
print(find_min_max_wrapper(test2))  # Expected: (11, 90)

test3 = [5]
print(find_min_max_wrapper(test3))  # Expected: (5, 5)
