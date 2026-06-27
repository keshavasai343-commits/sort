numbers = [64, 34, 25, 12, 22, 11, 90]

# 1. Built-in sort (ascending)
sorted_asc = sorted(numbers)
print("Ascending: ", sorted_asc)

# 2. Built-in sort (descending)
sorted_desc = sorted(numbers, reverse=True)
print("Descending:", sorted_desc)

# 3. Bubble sort (manual implementation)
def bubble_sort(arr):
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print("Bubble sort:", bubble_sort(numbers))

# 4. In-place sort (modifies original list)
numbers.sort()
print("In-place:  ", numbers)
