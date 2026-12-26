def subarray_sum(arr, k):
    prefix_count = {0: 1}

    prefix_sum = 0
    count = 0

    for num in arr:
        prefix_sum += num

        required = prefix_sum - k

        if required in prefix_count:
            count += prefix_count[required]

        prefix_count[prefix_sum] = prefix_count.get(prefix_sum, 0) + 1

    return count


arr = [1, 2, 3]
k = 3

print(subarray_sum(arr, k))