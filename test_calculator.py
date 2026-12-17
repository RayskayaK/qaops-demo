import os

import pytest

from calculator import add, divide


def test_add():
    assert add(2, 3) == 5


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_environment_parameter():
    env = os.getenv("ENV_NAME", "local")
    print(f"Tests run against environment: {env}")
    assert env in ("local", "qa", "stage")

def test_multiply():
    from calculator import multiply
    assert multiply(2, 3) == 7
