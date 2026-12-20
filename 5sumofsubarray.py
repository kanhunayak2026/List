def sumsubaary(arr):
    for i in range(len(arr)):
        total=0
        for j in range(i,len(arr)):
            total+=arr[j]
            print(total)
arr=[1,2,3,4,5]
sumsubaary(arr)