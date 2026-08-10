from pkg.calculator import Calculator

def test_calculator():
    calculator = Calculator()
    
    # The bug was here: 3 + 7 * 2 = 3 + 14 = 17
    expression = "3 + 7 * 2"
    result = calculator.evaluate(expression)
    print(f"Expression: {expression}")
    print(f"Result: {result}")
    
    assert result == 17, f"Expected 17, but got {result}"
    print("Test passed!")

if __name__ == "__main__":
    test_calculator()
