# Simple Calculator Program
# This program performs basic arithmetic operations on two numbers.

try:
    # Taking user inputs
    first_number = int(input("Enter first number: "))
    second_number = int(input("Enter second number: "))

    print("\nResults:")

    # Addition
    print(f"{first_number} + {second_number} = {first_number + second_number}")

    # Subtraction
    print(f"{first_number} - {second_number} = {first_number - second_number}")

    # Multiplication
    print(f"{first_number} * {second_number} = {first_number * second_number}")

    # Division (handling division by zero)
    if second_number != 0:
        print(f"{first_number} / {second_number} = {round(first_number / second_number, 2)}")
    else:
        print("Division by zero is not allowed.")

    # Modulus (handling division by zero)
    if second_number != 0:
        print(f"{first_number} % {second_number} = {first_number % second_number}")
    else:
        print("Modulus by zero is not allowed.")

    # Exponentiation
    print(f"{first_number} ^ {second_number} = {first_number ** second_number}")

except ValueError:
    print("Invalid input! Please enter numeric values only.")

except Exception:
    print("Something went wrong. Please try again.")