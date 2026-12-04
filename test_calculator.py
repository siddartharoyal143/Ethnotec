
# Automated Unit Testing using Pytest

import pytest

from calculator import add, subtract, multiply, divide


# Test Addition
def test_add():
    assert add(10, 5) == 15


# Test Subtraction
def test_subtract():
    assert subtract(10, 5) == 5


# Test Multiplication
def test_multiply():
    assert multiply(10, 5) == 50


# Test Division
def test_divide():
    assert divide(10, 5) == 2


# Test Negative Numbers
def test_negative_numbers():
    assert add(-10, 5) == -5


# Test Zero
def test_zero():
    assert multiply(10, 0) == 0


# Test Division by Zero
def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
