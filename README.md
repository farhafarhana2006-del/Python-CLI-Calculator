# Python CLI Calculator

**Elevate Labs – Python Developer Internship**  
**Task 1 – Calculator CLI App**

## Author

Syed Farhana

## Project Objective

Build a simple, reliable Python command-line calculator that performs basic arithmetic, validates user input, and keeps running until the user chooses to exit.

## Project Description

Python CLI Calculator is an interactive terminal application. The user selects an operation, enters two numbers, and sees a clearly formatted result. The application handles invalid entries and division by zero without terminating unexpectedly.

## Features

- Addition, subtraction, multiplication, and division
- Interactive menu that continues until the user selects Exit
- Decimal and negative number support
- Validation for non-numeric and non-finite numeric input
- Clear handling of invalid menu choices and division by zero
- Separate functions for each arithmetic operation
- No third-party dependencies

## Technologies Used

- Python 3
- Python standard library (`math`)

## Python Concepts Used

- Functions, parameters, and return values
- `input()` and numeric type conversion
- `while` loops and conditional statements (`if`, `elif`, `else`)
- `try-except` exception handling
- Formatted strings
- The `if __name__ == "__main__":` entry point

## Project Structure

```text
Python-CLI-Calculator/
├── calculator.py
├── README.md
└── .gitignore
```

## Installation

Install Python 3 if it is not already available. No packages need to be installed.

Check the installation in a terminal:

```text
python --version
```

Depending on your system, the command may be `python3 --version` or `py --version`.

## Run the Application

1. Open the `Python-CLI-Calculator` folder in Visual Studio Code.
2. Select **Terminal > New Terminal**.
3. Run the application:

   ```text
   python calculator.py
   ```

   If needed, use `python3 calculator.py` or `py calculator.py`.
4. Choose an operation from 1 to 5. For operations 1–4, enter two numbers when prompted.
5. Select 5 to exit.

## Sample Terminal Output

```text
====================================
PYTHON CLI CALCULATOR

Welcome! Perform your calculations.

Select an operation:

1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit

Enter your choice (1-5):
1
Enter first number:
12
Enter second number:
3

---
Result: 12 + 3 = 15

Continue with another calculation.
```

## Testing

The application was run in the terminal with inputs covering:

- Addition: `12 + 3 = 15`
- Subtraction: `12 - 3 = 9`
- Multiplication: `12 * 3 = 36`
- Division: `12 / 3 = 4`
- Division by zero
- Decimal and negative operands
- Invalid menu selections
- Non-numeric and non-finite numeric input
- Exit after calculations and immediate exit

## Error Handling

- Non-numeric values are caught and reported; the application returns to the menu.
- `NaN` and infinity are rejected because they are not finite numbers.
- Division by zero raises a `ZeroDivisionError` in the division function and displays a helpful message in the menu.
- Invalid menu choices display guidance and allow the user to try again.
