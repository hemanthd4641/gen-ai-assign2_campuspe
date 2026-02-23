# Personal Bio Card Program
# This program collects user details and prints them in a formatted box.

try:
    # Taking user inputs
    name = input("Enter your name: ")
    
    # Converting age to integer
    age = int(input("Enter your age: "))
    
    course = input("Enter your course: ")
    college = input("Enter your college: ")
    email = input("Enter your email: ")

    # Checking for invalid age
    if age <= 0:
        raise ValueError("Age must be a positive number.")

    # Printing formatted bio card
    print("\n" + "*" * 35)
    print("*       STUDENT BIO CARD       *")
    print("*" * 35)
    print(f"* Name    : {name}")
    print(f"* Age     : {age} years")
    print(f"* Course  : {course}")
    print(f"* College : {college}")
    print(f"* Email   : {email}")
    print("*" * 35)

except ValueError:
    print("Invalid input! Please enter correct details.")

except Exception:
    print("Something went wrong. Please try again.")