def calculate(expression: str) -> float:
    """Evaluate a simple arithmetic expression.

    Supports +, -, *, /, parentheses, and floating-point numbers.
    """
    try:
        # Define the set of permitted characters for arithmetic expressions.
        allowed_chars = "0123456789.+-*/() "

        # Ensure the expression contains only allowed arithmetic characters.
        if not all(char in allowed_chars for char in expression):
            raise ValueError("Expression contains invalid characters.")

        # Evaluate the arithmetic expression safely by disabling builtins.
        result = eval(expression, {"__builtins__": None}, {})

        # Convert the result to float to standardize numeric output.
        return float(result)
    except ZeroDivisionError:
        # Catch explicit division-by-zero errors and raise a user-friendly exception.
        raise ValueError("Division by zero is not allowed.")
    except Exception as exc:
        # Catch any other evaluation errors and wrap them in a ValueError.
        raise ValueError(f"Invalid arithmetic expression: {exc}") from exc


if __name__ == "__main__":
    import sys

    # Require a command-line argument for the expression to evaluate.
    if len(sys.argv) < 2:
        print("Usage: python calculator.py '<expression>'")
        print("Example: python calculator.py '3 + 5 * (2 - 1)'")
        sys.exit(1)

    # Read the arithmetic expression from the first CLI argument.
    expression = sys.argv[1]

    try:
        # Calculate the expression and print the result.
        answer = calculate(expression)
        print(answer)
    except ValueError as err:
        # Print a friendly error message if the calculation fails.
        print(f"Error: {err}")
        sys.exit(1)
