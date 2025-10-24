def shell(arr):
    size = len(arr)
    gap = size // 2
    
    while gap > 0:
        for i in range(gap, size):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2

arr = [22,12,23,90,21212,222,1]

print("Исходный массив:", arr)
shell(arr)
print("Отсортированный массив:", arr)

