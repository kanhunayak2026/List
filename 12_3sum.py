#Given an integer array, find all unique triplets whose sum equals zero.
def three_sum(arr):
    result=[]
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            for k in range(j+1,len(arr)):
                if arr[i]+arr[j]+arr[k]==0:
                    triplet=sorted([arr[i],arr[j],arr[k]])
                    if triplet not in result:
                        result.append(triplet)
    return result

arr = [-1, 0, 1, 2, -1, -4]
print(three_sum(arr))
# it is a brute force sloved
# time complexity is O(n3)

                