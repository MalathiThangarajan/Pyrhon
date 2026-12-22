arr = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target: "))

left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        print("Index:", mid)
        break

    elif arr[mid] < target:
        left = mid + 1

    else:
        right = mid - 1

else:
    print("Element not found")