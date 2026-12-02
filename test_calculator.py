
import pytest

from calculator import *

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_divide():
    assert divide(10, 2) == 5.0

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_subtract():
            assert subtract(10, 3) == 7
            assert subtract(-2, -5) == 3

def test_multiply():
    # Обычный случай
    assert multiply(3, 4) == 12

    # Умножение на ноль (очень частый кейс!)
    assert multiply(5, 0) == 0
    assert multiply(0, 100) == 0

    # Отрицательные числа
    assert multiply(-2, 3) == -6
    assert multiply(-2, -3) == 6  # минус на минус даёт плюс

    # Дробные числа
    assert multiply(2.5, 4) == 10.0

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (5, 0, 0),
    (-2, 4, -8),
    (0, -10, 0),
    (1.5, 2, 3.0),
])
def test_multiply_parametrized(a, b, expected):
    assert multiply(a, b) == expected

def test_multiply_with_strings():
    # Мы ожидаем, что функция выбросит TypeError
    with pytest.raises(TypeError):
        multiply("привет", 5)

    with pytest.raises(TypeError):
        multiply(10, "мир")

def test_multiply_using_fixture(sample_numbers):
    a, b = sample_numbers  # распаковываем кортеж (10, 5)
    assert multiply(a, b) == 50