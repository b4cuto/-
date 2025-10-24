def evaluate(expression):
    def apply_operator(operators, values):
        # Выполняем операцию над последними двумя числами из стека
        operator = operators.pop()
        right = values.pop()
        left = values.pop()

        if operator == '+':
            values.append(left + right)
        elif operator == '-':
            values.append(left - right)
        elif operator == '*':
            values.append(left * right)
        elif operator == '/':
            if right == 0:
                raise ValueError("Нельзя делить на ноль!")
            values.append(left / right)

    def precedence(op):
        # Приоритет оператора
        if op in ('+', '-'):
            return 1
        if op in ('*', '/'):
            return 2
        return 0

    values = []
    operators = []
    i = 0
    prev_char = None  

    while i < len(expression):
        if expression[i] == ' ':
            i += 1
            continue

        # Обработка чисел
        if expression[i].isdigit() or (expression[i] == '-' and (i == 0 or expression[i - 1] in "(+-*/")):
            val = 0
            negative = False
            
            # Проверка на отрицательное число
            if expression[i] == '-':
                negative = True
                i += 1
            
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                if expression[i] == '.':
                    decimal_part = 0.1
                    i += 1
                    while i < len(expression) and expression[i].isdigit():
                        val += int(expression[i]) * decimal_part
                        decimal_part /= 10
                        i += 1
                else:
                    val = val * 10 + int(expression[i])
                    i += 1
            
            if negative:
                val = -val
                
            values.append(val)
            prev_char = 'number'  
            continue

        
        elif expression[i] == '(':
            # Если перед скобкой стоит число или закрывающая скобка
            if prev_char == 'number' or prev_char == ')':
                raise ValueError(f"Некорректный ввод: отсутствует оператор перед скобкой")
            operators.append(expression[i])
            prev_char = '('

        
        elif expression[i] == ')':
            # проверка выражения перед скобкой
            if prev_char in ('operator', '('):
                raise ValueError("Некорректный ввод: пустые скобки или отсутствует выражение перед закрывающей скобкой")
            while operators and operators[-1] != '(':
                apply_operator(operators, values)
            operators.pop()
            prev_char = ')'

       
        elif expression[i] in "+-*/":
            # проверка правильности написания операторов
            if prev_char in ('operator', None):
                raise ValueError(f"Некорректный ввод: два оператора подряд или выражение начинается с оператора '{expression[i]}'")
            while operators and precedence(operators[-1]) >= precedence(expression[i]):
                apply_operator(operators, values)
            operators.append(expression[i])
            prev_char = 'operator'  

        i += 1

    
    if prev_char == 'operator':
        raise ValueError("Некорректное завершение: оператор в конце выражения")

    while operators:
        apply_operator(operators, values)

    return values[-1]

def calculate_expression(expression):
    
    if not expression.endswith('='):
        raise ValueError("Выражение должно заканчиваться знаком '='")

    expression = expression[:-1]  

    # правильность расстановки скобок
    if not check_brackets(expression):
        raise ValueError("Ошибка в расстановке скобок!")

    try:
        
        result = evaluate(expression)
    except ValueError as e:
        
        raise ValueError(f"Ошибка при вычислении выражения: {e}")

    return result

def check_brackets(expression):
    # Проверка правильности скобок
    stack = []
    for char in expression:
        if char == '(':
            stack.append(char)  
        elif char == ')':
            if not stack or stack.pop() != '(':
                return False  # скобки не правильные
    return len(stack) == 0  # скобки правильные


expression = input("Введите математическое выражение, заканчивающееся знаком '=': ")

try:
    
    result = calculate_expression(expression)
    print(f"Результат: {result}")
except ValueError as e:
    # вывод ошибки
    print(e)

