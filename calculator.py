def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Деление на ноль запрещено")
    return a / b

def subtract(a, b):
    return a - b


def multiply(a, b):
    # Сначала проверяем, что оба аргумента — числа (int или float)
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Оба аргумента должны быть числами (int или float)")

    return a * b


