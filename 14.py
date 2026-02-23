# Factorial Calculator
# This program calculates factorial of a number using a loop
# and displays step-by-step calculation.

try:
    # Taking input
    number = int(input("Enter a number: "))

    # Handling negative numbers
    if number < 0:
        print("Factorial is not defined for negative numbers.")

    # Handling 0 separately
    elif number == 0:
        print("0! = 1")

    else:
        factorial_result = 1
        calculation_steps = ""

        # Calculating factorial using loop
        for value in range(number, 0, -1):
            factorial_result *= value
            calculation_steps += str(value)

            if value != 1:
                calculation_steps += " x "

        # Displaying result
        print(f"{number}! = {calculation_steps} = {factorial_result}")

except ValueError:
    print("Invalid input! Please enter a valid integer.")

except Exception:
    print("Something went wrong. Please try again.")