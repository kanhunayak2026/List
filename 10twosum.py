# this is the optimizied solution to the problem so dont think about it
def two_sum(arr,target):
    for i in range (len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]+ arr[j]==target:
                return [i,j]
    return None
arr=[2,7,11,15]
target=90
print(two_sum(arr,target))
