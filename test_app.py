# Testing GitHub Actions

def test_addition():
    assert 2 + 2 == 4

def test_subtraction():
    assert 5 - 3 == 2

def test_multiplication():
    assert 3 * 4 == 12

def test_division():
    assert 10 / 2 == 5

def test_string():
    assert "hello".upper() == "HELLO"

def test_string_length():
    assert len("Python") == 6

def test_list_length():
    assert len([1, 2, 3]) == 3

def test_list_contains():
    assert 2 in [1, 2, 3]

def test_empty_list():
    assert len([]) == 0

def test_negative_number():
    assert -5 < 0
