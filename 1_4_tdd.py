# Step 1: Write the test first (RED phase)
import unittest

class TestCalculator(unittest.TestCase):
    def test_add_two_numbers(self):
        calc = Calculator()
        result = calc.add(2, 3)
        self.assertEqual(result, 5)
    
    def test_add_negative_numbers(self):
        calc = Calculator()
        result = calc.add(-1, -1)
        self.assertEqual(result, -2)


# Step 2 + 3: Implement (GREEN + REFACTOR)
class Calculator:
    """A simple calculator with basic operations."""
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers and return the result."""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both arguments must be numbers")
        return a + b


# Display output
if __name__ == "__main__":
    # Run sample output
    calc = Calculator()
    print("Sample Output:")
    print("2 + 3 =", calc.add(2, 3))
    print("-1 + -1 =", calc.add(-1, -1))
    print()

    # Run tests
    print("Running unit tests...\n")
    unittest.main(exit=False)
