def max_sum(arr,k):
    window_sum=sum(arr[:k])
    max_sum=window_sum
    for i in range(k,len(arr)):
        window_sum=window_sum-arr[i-k]+arr[i]
        max_sum=max(max_sum,window_sum)
    return max_sum
arr=[1,2,3,4,5,6,7,8]
k=4
print(max_sum(arr,k))
#we have done somthing new for now can you we have the sum of it