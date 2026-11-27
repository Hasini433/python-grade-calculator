import pytest

from grade_calculator import (
    calculate_total,
    calculate_percentage,
    calculate_grade,
)


def test_calculate_total():
    assert calculate_total([80, 90, 70]) == 240


def test_calculate_percentage():
    assert calculate_percentage([80, 90, 70]) == 80


def test_calculate_grade():
    assert calculate_grade(95) == "A"


def test_empty_marks():
    with pytest.raises(ValueError):
        calculate_percentage([])
