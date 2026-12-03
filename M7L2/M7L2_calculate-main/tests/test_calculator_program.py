import pytest
from calculate.calculator_program import calculate


def test_calculate_addition():
    assert calculate(1, 1, '+') == 2


def test_calculate_subtraction():
    assert calculate(10, 4, '-') == 6


def test_calculate_multiplication():
    assert calculate(3, 5, '*') == 15


def test_calculate_division():
    assert calculate(8, 2, '/') == 4


def test_calculate_division_by_zero():
    assert calculate(10, 0, '/') == "Ошибка: Деление на ноль."


def test_calculate_negative_numbers():
    assert calculate(-4, -6, '+') == -10
    assert calculate(-5, 3, '*') == -15


def test_calculate_floats():
    assert calculate(2.5, 1.5, '+') == 4.0
    assert calculate(5.0, 2.0, '/') == 2.5


def test_calculate_unknown_operation():
    assert calculate(5, 5, 'unknown') == "Неизвестная операция."