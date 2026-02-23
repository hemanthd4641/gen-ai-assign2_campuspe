# Number System Functions Program
# This program implements various mathematical functions with a menu system.

# 1. Factorial
def factorial(n):
    if n < 0:
        return "Factorial not defined for negative numbers."
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# 2. Prime Check
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# 3. Fibonacci (nth term)
def fibonacci(n):
    if n < 0:
        return "Fibonacci not defined for negative numbers."
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# 4. Sum of Digits
def sum_of_digits(n):
    return sum(int(digit) for digit in str(abs(n)))


# 5. Reverse Number
def reverse_number(n):
    sign = -1 if n < 0 else 1
    reversed_num = int(str(abs(n))[::-1])
    return sign * reversed_num


# 6. Armstrong Number Check
def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == abs(n)

# 7. GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


# 8. LCM
def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


# 9. Perfect Number Check
def is_perfect_number(n):
    if n <= 0:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n


# 10. Menu Function
def math_menu():
    while True:
        try:
            print("\n=== NUMBER SYSTEM FUNCTIONS ===")
            print("1. Factorial")
            print("2. Prime Check")
            print("3. Fibonacci")
            print("4. Sum of Digits")
            print("5. Reverse Number")
            print("6. Armstrong Check")
            print("7. GCD")
            print("8. LCM")
            print("9. Perfect Number Check")
            print("10. Exit")

            choice = int(input("Enter your choice (1-10): "))

            if choice == 10:
                print("Exiting program. Thank you!")
                break

            if choice in [1, 2, 3, 4, 5, 6, 9]:
                number = int(input("Enter number: "))

                if choice == 1:
                    print("Result:", factorial(number))

                elif choice == 2:
                    print("Prime:" , is_prime(number))

                elif choice == 3:
                    print("Fibonacci term:", fibonacci(number))

                elif choice == 4:
                    print("Sum of digits:", sum_of_digits(number))

                elif choice == 5:
                    print("Reversed number:", reverse_number(number))

                elif choice == 6:
                    print("Armstrong:" , is_armstrong(number))

                elif choice == 9:
                    print("Perfect Number:" , is_perfect_number(number))

            elif choice in [7, 8]:
                num1 = int(input("Enter first number: "))
                num2 = int(input("Enter second number: "))

                if choice == 7:
                    print("GCD:", gcd(num1, num2))
                else:
                    print("LCM:", lcm(num1, num2))

            else:
                print("Invalid choice! Please select 1-10.")

        except ValueError:
            print("Invalid input! Please enter integers only.")
        except Exception:
            print("Something went wrong. Please try again.")


# Calling the menu
math_menu()