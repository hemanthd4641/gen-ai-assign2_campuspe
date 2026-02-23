# Advanced Calculator using Functions
# Includes basic operations + square root + percentage

import math  # For square root function

# Basic Arithmetic Functions

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def modulus(a, b):
    if b == 0:
        return "Error: Modulus by zero is not allowed."
    return a % b


def power(a, b):
    return a ** b


# Extra Advanced Functions

def square_root(a):
    if a < 0:
        return "Error: Square root of negative number is not allowed."
    return math.sqrt(a)


def percentage(a, b):
    # Calculates percentage of 'a' with respect to 'b'
    if b == 0:
        return "Error: Cannot calculate percentage with denominator 0."
    return (a / b) * 100


# Main Calculator Function


def calculator():
    while True:
        try:
            print("\n=== ADVANCED CALCULATOR ===")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Modulus")
            print("6. Power")
            print("7. Square Root")
            print("8. Percentage")
            print("9. Exit")

            choice = int(input("Enter your choice (1-9): "))

            # Exit option
            if choice == 9:
                print("Thank you for using Advanced Calculator!")
                break

            # Square root needs only one input
            if choice == 7:
                number = float(input("Enter number: "))
                result = square_root(number)
                print("Result:", result)

            # Percentage needs two inputs
            elif choice == 8:
                value = float(input("Enter value: "))
                total = float(input("Enter total: "))
                result = percentage(value, total)
                print(f"Result: {result}%")

            # Other operations need two numbers
            elif choice in [1, 2, 3, 4, 5, 6]:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == 1:
                    result = add(num1, num2)
                elif choice == 2:
                    result = subtract(num1, num2)
                elif choice == 3:
                    result = multiply(num1, num2)
                elif choice == 4:
                    result = divide(num1, num2)
                elif choice == 5:
                    result = modulus(num1, num2)
                elif choice == 6:
                    result = power(num1, num2)

                print("Result:", result)

            else:
                print("Invalid choice! Please select between 1 and 9.")

        except ValueError:
            print("Invalid input! Please enter numeric values only.")

        except Exception:
            print("Something went wrong. Please try again.")


# Calling the main calculator function
calculator()