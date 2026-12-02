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


def test_power():
    assert calc.power(2, 10) == 1024


def test_power_overflow():
    with pytest.raises(ValueError, match="result is too large") as error:
        calc.power(10, 400)
    assert error.value.__suppress_context__


@pytest.mark.parametrize("zero", [0, 0.0, -0.0])
def test_power_zero_to_negative(zero):
    with pytest.raises(ValueError, match="can't divide by zero") as error:
        calc.power(zero, -1)
    assert error.value.__context__ is None


def test_power_not_real():
    with pytest.raises(ValueError, match="result is not a real number") as error:
        calc.power(-8, 0.5)
    assert error.value.__suppress_context__


def test_power_infinite_input_is_not_overflow():
    assert calc.power(float("inf"), 2) == float("inf")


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


def test_cli_pow(monkeypatch, capsys):
    assert run_cli(monkeypatch, "pow", "2", "10") == 0
    assert capsys.readouterr().out == "1024\n"


@pytest.mark.parametrize(("a", "b", "message"), [
    ("10", "400", "result is too large"),
    ("0", "-1", "can't divide by zero"),
    ("-8", "0.5", "result is not a real number"),
])
def test_cli_pow_errors(monkeypatch, capsys, a, b, message):
    assert run_cli(monkeypatch, "pow", a, b) == 2
    out = capsys.readouterr()
    assert out.out == ""
    assert message in out.err
    assert "Traceback" not in out.err


def test_public_functions_have_one_line_docstrings():
    public = [name for name, value in vars(calc).items()
              if callable(value) and getattr(value, "__module__", None) == "calc" and not name.startswith("_")]
    assert {"add", "subtract", "multiply", "divide", "power", "main"} <= set(public)
    for name in public:
        doc = getattr(calc, name).__doc__
        assert doc and doc.strip() and "\n" not in doc.strip(), name


def test_cli_without_arguments_prints_usage(monkeypatch, capsys):
    assert run_cli(monkeypatch) == 2
    out = capsys.readouterr()
    assert out.out == ""
    usage = out.err.splitlines()[0]
    assert usage.startswith("usage: calc")
    assert all(command in usage for command in ("mul", "div", "pow", "mod"))


def test_cli_help_describes_every_command(monkeypatch, capsys):
    monkeypatch.setenv("COLUMNS", "200")
    assert run_cli(monkeypatch, "--help") == 0
    out = capsys.readouterr()
    assert out.err == ""
    commands = out.out.splitlines()[0].split("{")[1].split("}")[0].split(",")
    assert {"mul", "div", "pow", "mod"} <= set(commands)
    lines = out.out.splitlines()
    for command in commands:
        described = [line.split(None, 1) for line in lines if line.split(None, 1)[:1] == [command]]
        assert len(described) == 1 and len(described[0]) == 2 and described[0][1].strip(), command


def test_modulo_follows_python_sign_rule():
    assert calc.modulo(7, 3) == 1
    assert calc.modulo(-7, 3) == 2
    assert calc.modulo(7.5, 2) == 1.5


@pytest.mark.parametrize("zero", [0, 0.0, -0.0])
def test_modulo_by_zero(zero):
    with pytest.raises(ValueError, match="can't divide by zero") as error:
        calc.modulo(7, zero)
    assert error.value.__context__ is None


def test_cli_mod(monkeypatch, capsys):
    assert run_cli(monkeypatch, "mod", "7", "3") == 0
    assert capsys.readouterr().out == "1\n"


def test_cli_mod_negative(monkeypatch, capsys):
    assert run_cli(monkeypatch, "mod", "-7", "3") == 0
    assert capsys.readouterr().out == "2\n"


@pytest.mark.parametrize("zero", ["0", "0.0", "-0"])
def test_cli_mod_by_zero(monkeypatch, capsys, zero):
    assert run_cli(monkeypatch, "mod", "7", zero) == 2
    out = capsys.readouterr()
    assert out.out == ""
    assert "can't divide by zero" in out.err
