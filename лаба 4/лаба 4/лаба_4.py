def find_numbers(x):
    result = set()  
    number1 = 1

    while number1 <= x:
        number2 = 1
        while number2 * number1 <= x:
            number3 = 1
            while number3 * number2 * number1 <= x:
                result.add(number1 * number2 * number3)
                number3 *= 7
            number2 *= 5
        number1 *= 3

    for num in sorted(result):
        print(num)


x = int(input("Введите число x: "))
find_numbers(x)


