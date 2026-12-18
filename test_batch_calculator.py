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

def test_negative_number():
    result = process_calculation("subtract", "10", "-3")
    assert result == ("OK", 13, "")


def test_decimal_number():
    status, result, error = process_calculation("multiply", "2.5", "4")
    assert status == "OK"
    assert result == pytest.approx(10)
    assert error == ""


def test_whitespace():
    result = process_calculation(" add ", " 4 ", " 5 ")
    assert result == ("OK", 9, "")


def test_unknown_operation():
    result = process_calculation("power", "2", "3")
    assert result == ("ERROR", "", "UNKNOWN_OPERATION")


def test_invalid_number_text():
    result = process_calculation("add", "abc", "5")
    assert result == ("ERROR", "", "INVALID_NUMBER")


def test_invalid_number_empty():
    result = process_calculation("add", "", "5")
    assert result == ("ERROR", "", "INVALID_NUMBER")


def test_division_by_zero():
    result = process_calculation("divide", "10", "0")
    assert result == ("ERROR", "", "DIVISION_BY_ZERO")


def test_unknown_operation_priority():
    result = process_calculation("power", "abc", "5")
    assert result == ("ERROR", "", "UNKNOWN_OPERATION")


def test_invalid_number_priority_over_zero():
    result = process_calculation("divide", "abc", "0")
    assert result == ("ERROR", "", "INVALID_NUMBER")


def test_original_add():
    assert add(2, 3) == 5


def test_original_subtract():
    assert subtract(10, 3) == 7


def test_original_multiply():
    assert multiply(4, 3) == 12


def test_original_divide():
    assert divide(10, 2) == 5