
def test_addition():
    assert 10 + 20 == 30


def test_subtraction():
    assert 30 - 10 == 20


def test_multiplication():
    assert 5 * 4 == 20


def test_string():
    name = "Python"
    assert name == "Python"


def test_list_length():
    numbers = [10, 20, 30, 40]
    assert len(numbers) == 4
