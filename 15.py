# Prime Number Checker
# Part 1: Check if a single number is prime
# Part 2: Find all prime numbers in a given range

try:
    # PART 1: Single Number Check
    number = int(input("Enter a number: "))

    if number < 2:
        print(f"{number} is NOT a prime number.")
    elif number == 2:
        print("2 is a PRIME number.")
    else:
        is_prime = True

        # Checking divisibility from 2 to square root of number
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break

        if is_prime:
            print(f"{number} is a PRIME number.")
        else:
            print(f"{number} is NOT a prime number.")

    # PART 2: Prime Numbers in Range
    start_range = int(input("\nEnter start range: "))
    end_range = int(input("Enter end range: "))

    if start_range > end_range:
        raise ValueError("Start range cannot be greater than end range.")

    prime_numbers = []

    for current_number in range(start_range, end_range + 1):

        if current_number >= 2:
            is_prime = True

            for divisor in range(2, int(current_number ** 0.5) + 1):
                if current_number % divisor == 0:
                    is_prime = False
                    break

            if is_prime:
                prime_numbers.append(current_number)

    print("\nPrime numbers in the given range:")
    
    if prime_numbers:
        print(", ".join(map(str, prime_numbers)))
    else:
        print("No prime numbers found.")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")