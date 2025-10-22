import pytest
from calculator import Calculator

# Создаём объект калькулятора один раз для всех тестов
calc = Calculator()

def test_add():
    # Arrange - подготавливаем данные
    a = 5
    b = 3
    
    # Act - выполняем действие
    result = calc.add(a, b)
    
    # Assert - проверяем результат
    assert result == 8

def test_subtract():
    # Простой тест на вычитание
    result = calc.subtract(10, 4)
    assert result == 6

def test_multiply():
    # Тест умножения
    result = calc.multiply(3, 7)
    assert result == 21

def test_divide():
    # Тест деления
    result = calc.divide(15, 3)
    assert result == 5

def test_divide_by_zero():
    # Тест на ошибку - деление на ноль
    try:
        calc.divide(10, 0)
        assert False  # Если сюда дошли - ошибка!
    except ValueError:
        assert True  # Всё ок, ошибка поймана

def test_is_even():
    # Тест на чётность
    assert calc.is_even(4) == True
    assert calc.is_even(7) == False

def test_add_negative_numbers():
    # Тест с отрицательными числами
    result = calc.add(-5, -3)
    assert result == -8