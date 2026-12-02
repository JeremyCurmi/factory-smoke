"""A tiny calculator used to smoke-test the factory."""

import argparse
import math


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a minus b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b; raise ValueError when b is zero."""
    if b == 0:
        raise ValueError("can't divide by zero")
    result = a / b
    if math.isinf(result) and math.isfinite(a):
        raise ValueError("result is too large")
    return result


def power(a: float, b: float) -> float:
    """Return a raised to the power b; raise ValueError when that has no finite real result."""
    if a == 0 and b < 0:
        raise ValueError("can't divide by zero")
    try:
        return math.pow(a, b)
    except OverflowError:
        raise ValueError("result is too large") from None
    except ValueError:
        raise ValueError("result is not a real number") from None


def modulo(a: float, b: float) -> float:
    """Return the remainder of a divided by b, signed like b; raise ValueError when b is zero."""
    if b == 0:
        raise ValueError("can't divide by zero")
    return a % b


def main(argv: list[str] | None = None) -> int:
    """Run the calc command line on argv and return its exit code."""
    parser = argparse.ArgumentParser(prog="calc")
    commands = parser.add_subparsers(dest="command", required=True)
    mul = commands.add_parser("mul", help="multiply two numbers")
    mul.add_argument("a", type=float)
    mul.add_argument("b", type=float)
    div = commands.add_parser("div", help="divide two numbers")
    div.add_argument("a", type=float)
    div.add_argument("b", type=float)
    pow_ = commands.add_parser("pow", help="raise a number to a power")
    pow_.add_argument("a", type=float)
    pow_.add_argument("b", type=float)
    mod = commands.add_parser("mod", help="remainder of dividing two numbers")
    mod.add_argument("a", type=float)
    mod.add_argument("b", type=float)
    args = parser.parse_args(argv)
    operation = {"mul": multiply, "div": divide, "pow": power, "mod": modulo}[args.command]
    try:
        result = operation(args.a, args.b)
    except ValueError as error:
        parser.error(str(error))
    print(int(result) if result.is_integer() else result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
