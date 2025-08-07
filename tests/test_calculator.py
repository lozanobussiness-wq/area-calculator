# tests/test_calculator.py

from src.calculator import (
    area_square,
    area_rectangle,
    area_triangle
)

def test_area_square():
    # side = 5 → 5 * 5 = 25
    assert area_square(5) == 25

def test_area_rectangle():
    # length = 4, width = 3 → 4 * 3 = 12
    assert area_rectangle(4, 3) == 12

def test_area_triangle():
    # height = 10, base = 2 → (10 * 2) / 2 = 10
    assert area_triangle(10, 2) == 10
