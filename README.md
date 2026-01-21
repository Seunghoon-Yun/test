# Simple Calculator Project

A basic Python calculator with calculation history tracking.

## Current Features
- Addition
- Subtraction
- Multiplication
- Division
- **Calculation History**: Track all operations performed
  - View full history
  - Get last N operations
  - Clear history
  - Print formatted history

## Usage

```python
from calculator import Calculator

calc = Calculator()

# Perform calculations
calc.add(5, 3)
calc.multiply(10, 4)
calc.divide(20, 5)

# View history
calc.print_history()

# Get specific number of recent operations
recent = calc.get_last_n_operations(2)

# Clear history
calc.clear_history()
```

## Running Tests

```bash
python calculator.py
```

## Planned Features
See TODO comments in the code for planned enhancements:
- Power/exponentiation operations
- Square root calculation
- Enhanced error handling
