def maxsubbary(nums):
    current_sum=0
    max_sum=float('-inf')
    for num in nums:
        current_sum=max(num,current_sum+num)
        max_sum=max(max_sum,current_sum)
    return max_sum
arr = [2, -1, 3, -5, 4]
print(maxsubbary(arr))