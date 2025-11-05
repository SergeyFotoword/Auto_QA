from Lesson1.Hausaufgabe1.simple_math import SimpleMath
import pytest


@pytest.fixture
def simplemath():
    return SimpleMath()

def test_square_positive_numbers(simplemath):
    assert simplemath.square(5) == 25

def test_square_negative_numbers(simplemath):
    assert simplemath.square(-12) == 144

def test_square_zero(simplemath):
    assert simplemath.square(0) == 0

def test_cube_positive_numbers(simplemath):
    assert simplemath.cube(8) == 512

def test_cube_negative_numbers(simplemath):
    assert simplemath.cube(-10) == -1000

def test_cube_zero(simplemath):
    assert simplemath.cube(0) == 0
