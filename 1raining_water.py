def traps(arr):
    left=0
    right=len(arr)-1
    max_left=0
    max_right=0
    water=0
    while left<right:
        if arr[left]<arr[right]:
            if arr[left]>=max_left:
                max_left=arr[left]
            else:
                water+=max_left-arr[left]
            left+=1
        else:
            if arr[right]>=max_right:
                max_right=arr[right]
            else:
                water+=max_right-arr[right]
            right-=1
    return water
arr=[3,0,2,0,4]
print(traps(arr))