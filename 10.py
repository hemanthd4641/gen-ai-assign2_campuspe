# Simple ATM Simulator
# Initial balance is ₹10,000
# Minimum balance required is ₹500

try:
    account_balance = 10000
    minimum_balance = 500

    while True:
        print("\n=== ATM SIMULATOR ===")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        user_choice = int(input("Enter your choice (1-4): "))

        # Option 1: Check Balance
        if user_choice == 1:
            print(f"Current Balance: ₹{account_balance}")

        # Option 2: Deposit Money
        elif user_choice == 2:
            deposit_amount = float(input("Enter amount to deposit: "))

            if deposit_amount <= 0:
                print("Deposit amount must be positive.")
            else:
                account_balance += deposit_amount
                print("Deposit successful!")
                print(f"Updated Balance: ₹{account_balance}")

        # Option 3: Withdraw Money
        elif user_choice == 3:
            withdraw_amount = float(input("Enter amount to withdraw: "))

            if withdraw_amount <= 0:
                print("Withdrawal amount must be positive.")

            elif withdraw_amount > account_balance:
                print("Insufficient balance!")

            elif account_balance - withdraw_amount < minimum_balance:
                print("Cannot withdraw! Minimum balance of ₹500 must be maintained.")

            else:
                account_balance -= withdraw_amount
                print("Withdrawal successful!")
                print(f"Updated Balance: ₹{account_balance}")

        # Option 4: Exit
        elif user_choice == 4:
            print("Thank you for using ATM Simulator!")
            break

        else:
            print("Invalid choice! Please select between 1 and 4.")

except ValueError:
    print("Invalid input! Please enter numeric values only.")

except Exception:
    print("Something went wrong. Please try again.")