def calculate(expression: str) -> float:
    """Evaluate a simple arithmetic expression.

    Supports +, -, *, /, parentheses, and floating-point numbers.
    """
    try:
        # Restrict evaluation to arithmetic only by filtering allowed characters.
        allowed_chars = "0123456789.+-*/() "
        if not all(char in allowed_chars for char in expression):
            raise ValueError("Expression contains invalid characters.")

        result = eval(expression, {"__builtins__": None}, {})
        return float(result)
    except ZeroDivisionError:
        raise ValueError("Division by zero is not allowed.")
    except Exception as exc:
        raise ValueError(f"Invalid arithmetic expression: {exc}") from exc


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python calculator.py '<expression>'")
        print("Example: python calculator.py '3 + 5 * (2 - 1)'")
        sys.exit(1)

    expression = sys.argv[1]
    try:
        answer = calculate(expression)
        print(answer)
    except ValueError as err:
        print(f"Error: {err}")
        sys.exit(1)
