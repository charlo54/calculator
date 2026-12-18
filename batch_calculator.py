"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    #remove whitespace from inputs and check for errors
    a = a_text.strip()
    b = b_text.strip()
    #remove whitespace from operation and check for errors
    operation = operation.strip()

    if operation not in ["add", "subtract", "multiply", "divide"]:
        return ("ERROR", "", "UNKNOWN_OPERATION")
    #check if a and b are valid numbers and b can be integers or floats, so we need to check for both
    try:
        float(a)
        float(b)
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")
    if operation == "divide" and float(b) == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")
    if operation == "add":
        return ("OK", add(float(a), float(b)), "")
    elif operation == "subtract":
        return ("OK", subtract(float(a), float(b)), "")
    elif operation == "multiply":
        return ("OK", multiply(float(a), float(b)), "")
    elif operation == "divide":
        return ("OK", divide(float(a), float(b)), "")
