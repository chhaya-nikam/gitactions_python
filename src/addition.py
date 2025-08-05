#This code test the addition of two numbers 
def add_numbers(a, b):
    """
    Returns the sum of two numbers.

    Args:
        a (int or float): The first number.
        b (int or float): The second number.

    Returns:
        int or float: The sum of a and b.
    """
    return a + b

def test_add_numbers():
    assert add_numbers(1, 2) == 3
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0
    assert add_numbers(2.5, 3.5) == 6.0
    assert add_numbers(-2.5, -3.5) == -6.0
    assert add_numbers(100, 200) == 300
    assert add_numbers(1e10, 1e10) == 2e10
    
