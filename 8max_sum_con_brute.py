def max_sum(arr,k):
    max_sum=float('-inf')
    for i in range(len(arr)-k+1):
        current_sum=0
        for j in range(i,i+k):
            current_sum+=arr[j]
        max_sum=max(max_sum,current_sum)
    return max_sum
arr = [4, 2, 1, 7, 8, 1, 2]
print(max_sum(arr, 3))