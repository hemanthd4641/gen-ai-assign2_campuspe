# Bill Splitter Program
# This program calculates restaurant bill details and splits it among people.

try:
    # Taking inputs
    total_bill_amount = float(input("Enter total bill amount: "))
    number_of_people = int(input("Enter number of people: "))
    tax_percentage = float(input("Enter tax percentage: "))
    tip_percentage = float(input("Enter tip percentage: "))

    # Validating inputs
    if total_bill_amount < 0:
        raise ValueError("Bill amount cannot be negative.")
    if number_of_people <= 0:
        raise ValueError("Number of people must be greater than zero.")
    if tax_percentage < 0 or tip_percentage < 0:
        raise ValueError("Tax and Tip percentages cannot be negative.")

    # Calculations
    subtotal = total_bill_amount
    tax_amount = subtotal * (tax_percentage / 100)
    bill_after_tax = subtotal + tax_amount
    tip_amount = bill_after_tax * (tip_percentage / 100)
    final_total = bill_after_tax + tip_amount
    amount_per_person = final_total / number_of_people

    # Displaying results
    print("\n=== BILL BREAKDOWN ===")
    print(f"Subtotal: ₹{subtotal:.2f}")
    print(f"Tax ({tax_percentage}%): ₹{tax_amount:.2f}")
    print(f"After tax: ₹{bill_after_tax:.2f}")
    print(f"Tip ({tip_percentage}%): ₹{tip_amount:.2f}")
    print(f"Total: ₹{final_total:.2f}")
    print(f"Per person: ₹{amount_per_person:.2f}")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")