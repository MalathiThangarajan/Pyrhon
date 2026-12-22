def second_largest(arr):
    largest = float('-inf')
    second = float('-inf')

    for num in arr:
        if num > largest:
            second = largest
            largest = num

        elif num > second and num != largest:
            second = num

    return second


arr = [12, 45, 7, 89, 45, 67]
print(second_largest(arr))