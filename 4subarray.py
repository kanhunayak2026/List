#time complextity is N square
def subaary(arr):
    count=0
    for i in range(len(arr)):
        for j in range(i,len(arr)):
            print(arr[i:j+1])
            count+=1
    return count

arr=[1,2,3,4,5,6,7,8]
print(subaary(arr))

