
"""Complete this function for the SCCM4910 coursework."""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation."""

    operation = operation.strip()

    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    # Check 1: Is the operation recognised?
    if operation not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    # Check 2: Can both inputs be converted into numbers?
    try:
        a = float(a_text.strip())
        b = float(b_text.strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    # Check 3: Are we attempting to divide by zero?
    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    # Check 4: Perform the calculation.
    result = operations[operation](a, b)

    # Check 5: Return the successful result.
    return ("OK", result, "")