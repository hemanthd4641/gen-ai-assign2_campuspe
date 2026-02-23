# Leap Year Checker Program
# This program checks whether a given year is a leap year
# and explains the reason.

try:
    # Taking year input
    year = int(input("Enter a year: "))

    # Validating year
    if year <= 0:
        raise ValueError("Year must be a positive number.")

    print(f"\nChecking year: {year}")

    # Leap year logic
    if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
        print("Result: Leap Year")

        # Explaining reason
        if year % 400 == 0:
            print("Reason: Divisible by 400.")
        elif year % 100 == 0:
            print("Reason: Divisible by 100 but also divisible by 400.")
        else:
            print("Reason: Divisible by 4 and not divisible by 100.")

    else:
        print("Result: NOT a Leap Year")

        # Explaining reason
        if year % 4 != 0:
            print("Reason: Not divisible by 4.")
        elif year % 100 == 0 and year % 400 != 0:
            print("Reason: Divisible by 100 but not divisible by 400.")
        else:
            print("Reason: Does not satisfy leap year conditions.")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")