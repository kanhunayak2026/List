def maxsum(arr):
    max_sum=float('-inf')
    for i in range(len(arr)):
        total=0
        for j in range(i,len(arr)):
            total+=arr[j]
            if total>max_sum:
                max_sum=total
    return max_sum
arr = [2, -1, 3, -5, 4]
print(maxsum(arr))
