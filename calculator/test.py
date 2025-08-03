# Auto generated when fixing bug with prompt "fix the bug: 3 + 7 * 2 shouldn't be 20 when i use pkg/calculator.py"
from pkg.calculator import Calculator

calculator = Calculator()
result = calculator.evaluate("3 + 7 * 2")
print(result)

