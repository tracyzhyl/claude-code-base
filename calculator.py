"""A simple calculator module."""

from decimal import Decimal, InvalidOperation


def add(a, b):
    return float(Decimal(str(a)) + Decimal(str(b)))


def subtract(a, b):
    return float(Decimal(str(a)) - Decimal(str(b)))


def multiply(a, b):
    return float(Decimal(str(a)) * Decimal(str(b)))


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return float(Decimal(str(a)) / Decimal(str(b)))


def main():
    print("Simple Calculator")
    print("-" * 20)

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers")
        return

    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    try:
        print(f"{a} / {b} = {divide(a, b)}")
    except ValueError as e:
        print(f"Division error: {e}")


if __name__ == "__main__":
    main()
