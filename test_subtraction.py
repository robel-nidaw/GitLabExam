from subtraction import subtract

def test_subtract():
    assert subtract(10, 5) == 5

def test_negative():
    assert subtract(-2, -3) == 1

def test_zero():
    assert subtract(5, 0) == 5
    