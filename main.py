class Calculator:
    """A simple class to perform basic arithmetic."""
    
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

if __name__ == "__main__":
    calc = Calculator()
    val1, val2 = 10, 5
    print(f"Adding {val1} + {val2}: {calc.add(val1, val2)}")
    print(f"Subtracting {val1} - {val2}: {calc.subtract(val1, val2)}")
