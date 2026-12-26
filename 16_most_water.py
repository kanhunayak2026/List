def max_area(arr):
    left=0
    right=len(arr)-1
    max_water=0
    while left<right:
        width=right-left
        h=min(arr[left],arr[right])
        area=width*h
        max_water=max(max_water,area)
        if arr[left]<arr[right]:
            left+=1
        else:
            right-=1
    return max_water