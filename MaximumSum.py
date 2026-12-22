def max_sum(arr, k):
    window_sum = sum(arr[:k])
    maximum = window_sum

    for i in range(k, len(arr)):
        window_sum += arr[i]
        window_sum -= arr[i-k]

        maximum = max(maximum, window_sum)

    return maximum


arr = [2, 1, 5, 1, 3, 2]
print(max_sum(arr, 3))