"""A simple interactive command-line calculator."""

import math


def addition(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtraction(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiplication(a, b):
    """Return the product of two numbers."""
    return a * b


def division(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def get_number(prompt):
    """Read and validate a finite number entered by the user."""
    try:
        number = float(input(prompt))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return None

    if not math.isfinite(number):
        print("Invalid input. Please enter a finite number.")
        return None

    return number


def main():
    """Run the calculator until the user chooses to exit."""
    print("=" * 36)
    print("PYTHON CLI CALCULATOR")
    print()
    print("Welcome! Perform your calculations.")
    print()

    while True:
        print("Select an operation:")
        print()
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        print()

        choice = input("Enter your choice (1-5):\n").strip()

        if choice == "5":
            print("\nThank you for using Python CLI Calculator. Goodbye!")
            break
        elif choice in ("1", "2", "3", "4"):
            first_number = get_number("Enter first number:\n")
            if first_number is None:
                continue

            second_number = get_number("Enter second number:\n")
            if second_number is None:
                continue

            if choice == "1":
                result = addition(first_number, second_number)
                operator = "+"
            elif choice == "2":
                result = subtraction(first_number, second_number)
                operator = "-"
            elif choice == "3":
                result = multiplication(first_number, second_number)
                operator = "*"
            else:
                try:
                    result = division(first_number, second_number)
                    operator = "/"
                except ZeroDivisionError as error:
                    print(f"\nError: {error}")
                    print("Please choose another operation.")
                    print()
                    continue

            print("\n---")
            print(
                f"Result: {first_number:g} {operator} "
                f"{second_number:g} = {result:g}"
            )
            print("\nContinue with another calculation.\n")
        else:
            print("Invalid choice. Please enter a number from 1 to 5.\n")


if __name__ == "__main__":
    main()
