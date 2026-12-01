import calc


def test_add():
    assert calc.add(2, 3) == 5


def test_subtract():
    assert calc.subtract(5, 3) == 2


def test_subtract_below_zero():
    assert calc.subtract(3, 5) == -2


def test_multiply():
    assert calc.multiply(4, 3) == 12


def test_multiply_negative():
    assert calc.multiply(-2, 3) == -6
