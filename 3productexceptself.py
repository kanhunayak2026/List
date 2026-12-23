# and  it is very difficult and have
def productself(nums):
    n=len(nums)
    result=[1]*n
    prefix=1
    for i in range(n):
        result[i]=prefix
        prefix *=nums[i]
    suffix=1
    for i in range(n-1,-1,-1):
        result[i]*=suffix
        suffix*=nums[i]
    return result
nums = [7, 5, 3, 4]
print(productself(nums))