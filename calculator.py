"""
Simple Calculator Module

A basic calculator that supports addition, subtraction, multiplication, and division.

TODO: Add support for power/exponentiation operations
TODO: Add support for square root calculation
TODO: Add input validation to prevent division by zero with better error messages
FEATURE REQUEST: Add a calculation history feature to track previous operations
"""


class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, a, b):
        """Add two numbers"""
        return a + b

    def subtract(self, a, b):
        """Subtract b from a"""
        return a - b

    def multiply(self, a, b):
        """Multiply two numbers"""
        return a * b

    def divide(self, a, b):
        """Divide a by b"""
        # TODO: Better error handling for division by zero
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b


if __name__ == "__main__":
    calc = Calculator()

    print("Basic Calculator Tests:")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"20 / 4 = {calc.divide(20, 4)}")

    # TODO: Add tests for new features when implemented
