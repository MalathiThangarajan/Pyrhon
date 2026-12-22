def missing_number(arr, n):
    total = n * (n + 1) // 2

    actual = sum(arr)

    return total - actual


arr = [1, 2, 4, 5]
print(missing_number(arr, 5))