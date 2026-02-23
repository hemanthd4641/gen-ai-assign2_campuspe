# Sum and Average Calculator
# This program calculates sum, average, maximum, and minimum
# for a given number of user inputs.

try:
    # Asking how many numbers the user wants to enter
    total_numbers = int(input("How many numbers do you want to enter? "))

    # Validate input count
    if total_numbers <= 0:
        raise ValueError("Number count must be greater than zero.")

    numbers_list = []

    # Taking numbers using loop
    for index in range(1, total_numbers + 1):
        number = float(input(f"Enter number {index}: "))
        numbers_list.append(number)

    # Calculations
    total_sum = sum(numbers_list)
    average_value = total_sum / total_numbers
    maximum_value = max(numbers_list)
    minimum_value = min(numbers_list)

    # Displaying results
    print("\n=== RESULTS ===")
    print(f"Sum: {total_sum}")
    print(f"Average: {average_value:.2f}")
    print(f"Maximum: {maximum_value}")
    print(f"Minimum: {minimum_value}")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")