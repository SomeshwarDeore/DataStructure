def Binary_Search(Array: list, target: int) -> int:

    start = 0
    end = len(Array) - 1

    while start <= end:

        mid = start + (end - start) // 2

        if Array[mid] == target:
            return mid

        elif Array[mid] > target:
            end = mid - 1

        else:
            start = mid + 1

    return -1


Array = [8, 12, 13, 15, 17, 20, 34, 45]

target = int(input("Enter any number: "))

result = Binary_Search(Array, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")