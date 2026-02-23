# Age Calculator Program
# This program calculates age in different units based on birth year.

from datetime import datetime  # Importing datetime module

try:
    # Getting current year automatically
    current_year = datetime.now().year

    # Taking birth year input
    birth_year = int(input("Enter your birth year (YYYY): "))

    # Validating birth year
    if birth_year > current_year:
        raise ValueError("Birth year cannot be in the future.")

    if birth_year <= 0:
        raise ValueError("Please enter a valid year.")

    # Calculating current age
    current_age = current_year - birth_year

    # Calculating other age formats (approximate)
    age_in_months = current_age * 12
    age_in_days = current_age * 365
    age_in_hours = age_in_days * 24
    age_in_minutes = age_in_hours * 60

    # Years until 100
    years_until_100 = 100 - current_age

    print("\nResults:")
    print("Current Age:", current_age, "years")
    print("Age in Months:", age_in_months)
    print("Age in Days (approx):", age_in_days)
    print("Age in Hours:", age_in_hours)
    print("Age in Minutes:", age_in_minutes)

    if years_until_100 > 0:
        print("Years until 100:", years_until_100)
    else:
        print("You are already 100 or more!")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")