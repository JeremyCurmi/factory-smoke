import runpy
import sys

import pytest

import calc


def test_add():
    assert calc.add(2, 3) == 5


def test_subtract():
    assert calc.subtract(5, 3) == 2


def test_subtract_below_zero():
    assert calc.subtract(3, 5) == -2


def test_multiply():
    assert calc.multiply(4, 3) == 12


def test_multiply_negative():
    assert calc.multiply(-2, 3) == -6


def test_divide():
    assert calc.divide(10, 4) == 2.5


@pytest.mark.parametrize("zero", [0, 0.0, -0.0])
def test_divide_by_zero(zero):
    with pytest.raises(ValueError, match="can't divide by zero") as error:
        calc.divide(1, zero)
    assert error.value.__context__ is None


@pytest.mark.parametrize("a", [1e308, -1e308])
def test_divide_overflow(a):
    with pytest.raises(ValueError, match="result is too large"):
        calc.divide(a, 1e-308)


def test_divide_infinite_input_is_not_overflow():
    assert calc.divide(float("inf"), 2) == float("inf")


def run_cli(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["calc", *args])
    with pytest.raises(SystemExit) as exit:
        runpy.run_module("calc", run_name="__main__")
    return exit.value.code


def test_cli_mul(monkeypatch, capsys):
    assert run_cli(monkeypatch, "mul", "4", "3") == 0
    assert capsys.readouterr().out == "12\n"


def test_cli_mul_rejects_a_non_number(monkeypatch, capsys):
    assert run_cli(monkeypatch, "mul", "4", "x") == 2
    assert "'x'" in capsys.readouterr().err


def test_cli_div(monkeypatch, capsys):
    assert run_cli(monkeypatch, "div", "10", "4") == 0
    assert capsys.readouterr().out == "2.5\n"


def test_cli_div_whole_result(monkeypatch, capsys):
    assert run_cli(monkeypatch, "div", "10", "2") == 0
    assert capsys.readouterr().out == "5\n"


def test_cli_div_overflow(monkeypatch, capsys):
    assert run_cli(monkeypatch, "div", "1e308", "1e-308") == 2
    out = capsys.readouterr()
    assert out.out == ""
    assert "result is too large" in out.err


@pytest.mark.parametrize("zero", ["0", "0.0", "-0"])
def test_cli_div_by_zero(monkeypatch, capsys, zero):
    assert run_cli(monkeypatch, "div", "1", zero) == 2
    out = capsys.readouterr()
    assert out.out == ""
    assert "can't divide by zero" in out.err
