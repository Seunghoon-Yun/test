"""
Simple Calculator Module

A basic calculator that supports addition, subtraction, multiplication, and division.
Now includes calculation history tracking!

TODO: Add support for power/exponentiation operations
TODO: Add support for square root calculation
TODO: Add input validation to prevent division by zero with better error messages
"""


class Calculator:
    def __init__(self):
        self.result = 0
        self.history = []

    def _record_operation(self, operation, a, b, result):
        """Record an operation in the history"""
        self.history.append({
            'operation': operation,
            'operands': (a, b),
            'result': result,
            'expression': f"{a} {operation} {b} = {result}"
        })

    def add(self, a, b):
        """Add two numbers"""
        result = a + b
        self._record_operation('+', a, b, result)
        return result

    def subtract(self, a, b):
        """Subtract b from a"""
        result = a - b
        self._record_operation('-', a, b, result)
        return result

    def multiply(self, a, b):
        """Multiply two numbers"""
        result = a * b
        self._record_operation('*', a, b, result)
        return result

    def divide(self, a, b):
        """Divide a by b"""
        # TODO: Better error handling for division by zero
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self._record_operation('/', a, b, result)
        return result

    def get_history(self):
        """Get the full calculation history"""
        return self.history.copy()

    def get_last_n_operations(self, n=5):
        """Get the last n operations from history"""
        return self.history[-n:] if len(self.history) > 0 else []

    def clear_history(self):
        """Clear the calculation history"""
        self.history = []

    def print_history(self):
        """Print the calculation history in a readable format"""
        if not self.history:
            print("No calculations in history")
            return

        print("\nCalculation History:")
        print("-" * 40)
        for i, entry in enumerate(self.history, 1):
            print(f"{i}. {entry['expression']}")
        print("-" * 40)


if __name__ == "__main__":
    calc = Calculator()

    print("Basic Calculator Tests:")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"20 / 4 = {calc.divide(20, 4)}")

    # Demonstrate history feature
    calc.print_history()

    print("\n\nTesting History Features:")
    print(f"Total calculations: {len(calc.get_history())}")
    print(f"Last 2 operations: {[entry['expression'] for entry in calc.get_last_n_operations(2)]}")

    print("\nClearing history...")
    calc.clear_history()
    calc.print_history()

    print("\nAdding new calculations after clear:")
    calc.add(100, 50)
    calc.multiply(3, 14)
    calc.print_history()

    # TODO: Add tests for new features when implemented
