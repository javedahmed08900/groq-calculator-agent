from typing import Union

Number = Union[int, float]


def calculate(
    operation: str,
    number1: Number,
    number2: Number,
) -> Number:
    """Perform a basic arithmetic calculation."""

    if operation == "add":
        return number1 + number2

    if operation == "subtract":
        return number1 - number2

    if operation == "multiply":
        return number1 * number2

    if operation == "divide":
        if number2 == 0:
            raise ValueError("Division by zero is not allowed.")

        return number1 / number2

    raise ValueError(
        "Unsupported operation. Use add, subtract, multiply, or divide."
    )