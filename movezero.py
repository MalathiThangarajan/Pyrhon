def move_zeros(arr):
    position = 0

    for i in range(len(arr)):

        if arr[i] != 0:
            arr[position] = arr[i]
            position += 1

    while position < len(arr):
        arr[position] = 0
        position += 1

    return arr


arr = [0, 4, 0, 2, 7, 0, 9]
print(move_zeros(arr))