def sort(arr):
    gap = len(arr) 
    dist = 1.3 
    sorted = False

    while not sorted:
        gap = int(gap / dist) 
        if gap <= 1:
            gap = 1
            sorted = True 
        
        i = 0
        while i + gap < len(arr):
            if arr[i] > arr[i + gap]:
               
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                sorted = False 
            i += 1

    return arr

arr=[10,20,32,21,20,33]
print("исходный массив", arr)
sort(arr)
print("отсортированный массив",arr)

