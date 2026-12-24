def max_water(arr):
    max_water=0
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            width=j-i
            h=min(arr[i],arr[j])
            area=width*h
            max_water=max(max_water,area)
    return max_water
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
print(max_water(height))