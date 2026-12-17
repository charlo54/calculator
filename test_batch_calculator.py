from batch_calculator import add, subtract, divide, multiply

#must test the function process_calculation(operation, a_text, b_text)
#for example, think about a test that checks 
# operation: add
# first number:7
# second number: 8
# expected result: ("OK", 15, "")

def test_add():
	assert add(2,3) == 5

def test_divide():
	assert divide(6, 2) == 3

def test_subtract():
	assert subtract(57, 3) == 54

def test_multiply():
	assert multiply(5, 8) == 40

def test_divide_uneven():
	assert divide(5,2)==2.5

def test_subtract_float():
	assert subtract(5.5, 2.2) == 3.3

def test_process_calculation_add():
	assert process_calculation("add", "7", "8") == ("OK", 15.0, "")

def test_process_calculation_subtract():
	assert process_calculation("subtract", "10", "4") == ("OK", 6.0, "")

def test_process_calculation_multiply():
	assert process_calculation("multiply", "3", "5") == ("OK", 15.0, "")

def test_process_calculation_divide():
	assert process_calculation("divide", "10", "2") == ("OK", 5.0, "")

def test_process_calculation_unknown_operation():
	assert process_calculation("modulus", "10", "2") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_process_calculation_invalid_number():
	assert process_calculation("add", "ten", "2") == ("ERROR", "", "INVALID_NUMBER")

def test_process_calculation_division_by_zero():
	assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_process_calculation_whitespace():
	assert process_calculation(" add ", " 7 ", " 8 ") == ("OK", 15.0, "")

def test_process_calculation_float_numbers():
	assert process_calculation("add", "3.5", "2.5") == ("OK", 6.0, "")

def test_process_calculation_negative_numbers():
	assert process_calculation("subtract", "-5", "-3") == ("OK", -2.0, "")

def process_calculation(operation, a_text, b_text):
    raise NotImplementedError("complete")