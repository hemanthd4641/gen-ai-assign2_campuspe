# Multiplication Table Generator
# This program generates multiplication table for a given number and range.

try:
    # Taking user input
    number = int(input("Enter number: "))
    range_end = int(input("Enter range (end value): "))

    # Validating range
    if range_end <= 0:
        raise ValueError("Range must be greater than zero.")

    print(f"\nMultiplication Table of {number}:\n")

    # Generating multiplication table
    for multiplier in range(1, range_end + 1):
        result = number * multiplier
        print(f"{number} x {multiplier} = {result}")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")