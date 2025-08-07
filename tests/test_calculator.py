# tests/test_calculator.py
import pytest
from src.calculator import (
    area_square,
    area_rectangle,
    area_triangle,
    area_circle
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

def test_area_circle():
    # radio = 2 → pi * 2^2 aprox 12.566…
    assert area_circle(2) == pytest.approx(12.56637, rel=1e-3)
