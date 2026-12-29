#using user input
def binary_search(arr, low, high, key):
    if low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            return binary_search(arr, low, mid - 1, key)
        else:
            return binary_search(arr, mid + 1, high, key)

    return -1
arr = list(map(int, input("Enter array elements: ").split()))
arr.sort()

key = int(input("Enter element to search: "))

result = binary_search(arr, 0, len(arr) - 1, key)

if result != -1:
    print("Element found at position:", result + 1)
else:
    print("Element not found")

#without user input
def binary_search(arr, low, high, key):
    if low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            return binary_search(arr, low, mid - 1, key)
        else:
            return binary_search(arr, mid + 1, high, key)

    return -1
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]
key = 50

result = binary_search(arr, 0, len(arr) - 1, key)

if result != -1:
    print("Element found at position:", result + 1)
else:
    print("Element not found")
