# Palindrome Checker
# This program checks whether a word or number is a palindrome.
# It ignores case for words and shows step-by-step verification.

try:
    # Taking input
    user_input = input("Enter a word or number: ").strip()

    # Checking for empty input
    if not user_input:
        raise ValueError("Input cannot be empty.")

    # Converting to lowercase for case-insensitive comparison
    processed_input = user_input.lower()

    # Reversing the input
    reversed_input = processed_input[::-1]

    # Displaying step-by-step details
    print("\n=== PALINDROME CHECK ===")
    print("Original:", user_input)
    print("Reversed:", user_input[::-1])

    # Checking palindrome condition
    if processed_input == reversed_input:
        print("Result: PALINDROME")
    else:
        print("Result: NOT A PALINDROME")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")