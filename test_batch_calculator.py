from batch_calculator import process_calculation
import pytest
from calculator import add, subtract, multiply, divide



def test_add():
    result = process_calculation("add", "2", "5")
    assert result == ("OK", 7, "")


def test_subtract():
    result = process_calculation("subtract", "10", "4")
    assert result == ("OK", 6, "")


def test_multiply():
    result = process_calculation("multiply", "3", "4")
    assert result == ("OK", 12, "")


def test_divide():
    result = process_calculation("divide", "20", "4")
    assert result == ("OK", 5, "")
