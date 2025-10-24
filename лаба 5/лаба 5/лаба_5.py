def sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

    return arr
arr=[20,44,33,22,123721,1]
print("исходный массив", arr)
sort(arr)
print("отсортированный массив",arr)
