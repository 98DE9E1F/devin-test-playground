"""Tests for the Calculator class."""

import pytest
from src.calculator import Calculator


@pytest.fixture
def calc():
    """Create a fresh Calculator instance for each test."""
    return Calculator()


class TestAdd:
    def test_add_positive_numbers(self, calc):
        assert calc.add(2, 3) == 5

    def test_add_negative_numbers(self, calc):
        assert calc.add(-1, -1) == -2

    def test_add_zero(self, calc):
        assert calc.add(0, 5) == 5

    def test_add_floats(self, calc):
        assert calc.add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_subtract_positive(self, calc):
        assert calc.subtract(5, 3) == 2

    def test_subtract_negative_result(self, calc):
        assert calc.subtract(3, 5) == -2


class TestMultiply:
    def test_multiply_positive(self, calc):
        assert calc.multiply(3, 4) == 12

    def test_multiply_by_zero(self, calc):
        assert calc.multiply(5, 0) == 0


class TestDivide:
    def test_divide_positive(self, calc):
        assert calc.divide(10, 2) == 5.0

    def test_divide_float_result(self, calc):
        assert calc.divide(7, 2) == 3.5

    def test_divide_by_zero(self, calc):
        """This test exposes the division by zero bug."""
        with pytest.raises(ZeroDivisionError):
            calc.divide(10, 0)


class TestHistory:
    def test_history_records_operations(self, calc):
        calc.add(1, 2)
        calc.subtract(5, 3)
        history = calc.get_history()
        assert len(history) == 2
        assert "1 + 2 = 3" in history[0]

    def test_clear_history(self, calc):
        calc.add(1, 2)
        calc.clear_history()
        assert len(calc.get_history()) == 0
