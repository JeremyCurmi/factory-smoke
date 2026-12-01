"""A tiny calculator used to smoke-test the factory."""

import argparse


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("can't divide by zero")
    return a / b


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="calc")
    commands = parser.add_subparsers(dest="command", required=True)
    mul = commands.add_parser("mul", help="multiply two numbers")
    mul.add_argument("a", type=float)
    mul.add_argument("b", type=float)
    args = parser.parse_args(argv)
    result = multiply(args.a, args.b)
    print(int(result) if result.is_integer() else result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
