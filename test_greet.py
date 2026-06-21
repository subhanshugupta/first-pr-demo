from greet import greet


def test_greet_basic():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_different_name():
    assert greet("World") == "Hello, World!"


def test_greet_empty_string():
    assert greet("") == "Hello, !"
