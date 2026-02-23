# Ticket Pricing System
# This program calculates movie ticket price based on age and day discount.

try:
    # Taking inputs
    age = int(input("Enter age: "))
    day_of_week = input("Enter day of week: ").strip().lower()
    number_of_tickets = int(input("Enter number of tickets: "))

    # Validations
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if number_of_tickets <= 0:
        raise ValueError("Number of tickets must be greater than zero.")

    # Age-based pricing
    if age < 3:
        base_price = 0
        category = "Free"
    elif 3 <= age <= 12:
        base_price = 150
        category = "Child"
    elif 13 <= age <= 59:
        base_price = 300
        category = "Adult"
    else:
        base_price = 200
        category = "Senior"

    # Day-based discount
    if day_of_week in ["friday", "saturday", "sunday"]:
        discount_percentage = 20
    elif day_of_week in ["monday", "tuesday", "wednesday", "thursday"]:
        discount_percentage = 0
    else:
        raise ValueError("Invalid day entered.")

    # Calculations
    total_base_price = base_price * number_of_tickets
    discount_amount = total_base_price * (discount_percentage / 100)
    price_after_discount = total_base_price - discount_amount

    # Displaying results
    print("\n=== TICKET BILL SUMMARY ===")
    print(f"Category: {category}")
    print(f"Base price per ticket: ₹{base_price}")
    print(f"Total base price: ₹{total_base_price:.2f}")
    print(f"Discount: {discount_percentage}%")
    print(f"Discount amount: ₹{discount_amount:.2f}")
    print(f"Total amount to pay: ₹{price_after_discount:.2f}")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")