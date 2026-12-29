from app import add, greet, multiply


def test_add():
    assert add(10, 20) == 50


def test_multiply():
    assert multiply(5, 5) == 25


def test_greet():
    assert greet("Rahul") == "Hello, Rahul!"
   