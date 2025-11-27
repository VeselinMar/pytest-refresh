import pytest

# Equivalence classes
# Multiplication tests
# Two positive integers
# Identity: multiply by 1
# Zero: mutliply by 0
# positive by negative
# negative by negative
# floats
# ||||
# initiate a list of tuples representing the aforementioned cases
products = [
    (20, 20, 400),
    (5, 1, 5),
    (124141241242, 0, 0),
    (5, -2, -10),
    (-2, -2, 4),
    (2.5, 2, 5)
]

@pytest.mark.math
@pytest.mark.parametrize('a, b, product', products)
def test_multiplication(a, b, product):
    assert a * b == product