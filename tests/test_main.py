import pytest
from calculator.engine import calculate

def test_basic_operators():
    assert calculate("2+3") == "5"
    assert calculate("12-4") == "8"
    assert calculate("6×7") == "42"
    assert calculate("25÷5") == "5"

def test_floating_point():
    assert calculate("0.1+0.2") == "0.3"
    assert calculate("5÷2") == "2.5"

def test_percentage():
    assert calculate("50%") == "0.5"
    assert calculate("10+50%") == "10.5"

def test_sqrt():
    assert calculate("√9") == "3"
    assert calculate("√25") == "5"

def test_error_handling():
    assert calculate("5÷0") == "Error: Div by 0"
    assert calculate("some_random_input") == "Error"
    assert calculate("1++2") == "Error"
