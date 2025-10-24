def selection(a):
    size = len(a)
    for i in range(size):
        minim = i
        for j in range(i + 1, size):
            if a[j] < a[minim]:
                minim = j
        if minim != i:
            a[i], a[minim] = a[minim], a[i]


def main():
    a = [32, 45, 21, 10, 78, 67, 33, 54, 23]
    print("Исходный массив:", a)
    selection(a)
    print("Отсортированный массив:", a)

main()
