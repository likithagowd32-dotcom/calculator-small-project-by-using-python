"""
calculator.py
A modular calculator program using functions
"""

def add(a, b=0):
    """Return sum of two numbers"""
    return a + b


def subtract(a, b=0):
    """Return difference of two numbers"""
    return a - b


def multiply(a, b=1):
    """Return product of two numbers"""
    return a * b


def divide(a, b=1):
    """Return division of two numbers"""
    if b == 0:
        return "Error: Division by zero"
    return a / b


def main():
    """Main function"""
    print("Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1-4): ")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", add(a, b))
    elif choice == "2":
        print("Result:", subtract(a, b))
    elif choice == "3":
        print("Result:", multiply(a, b))
    elif choice == "4":
        print("Result:", divide(a, b))
    else:
        print("Invalid choice")


main()