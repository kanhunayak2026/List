def moves_zero(arr):
    j=0
    for i in range(len(arr)):
        if arr[i] !=0:
            arr[j]=arr[i]
            j+=1
    while j<len(arr):
        arr[j]=0
        j+=1
    return arr
arr = [0, 1, 0, 3, 12]
print(moves_zero(arr))
fff