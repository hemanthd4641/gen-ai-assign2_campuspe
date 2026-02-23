# Number Pattern Printer
# This program prints different number patterns based on user choice and height.

try:
    while True:
        print("\n=== NUMBER PATTERN PRINTER ===")
        print("1. Pattern 1")
        print("2. Pattern 2")
        print("3. Pattern 3")
        print("4. Pattern 4")
        print("5. Exit")

        user_choice = int(input("Enter your choice (1-5): "))

        if user_choice == 5:
            print("Thank you for using Pattern Printer!")
            break

        height = int(input("Enter height of pattern: "))

        if height <= 0:
            raise ValueError("Height must be greater than zero.")

        print("\nGenerated Pattern:\n")

        # Pattern 1
        # 1
        # 1 2
        # 1 2 3
        if user_choice == 1:
            for row in range(1, height + 1):
                for number in range(1, row + 1):
                    print(number, end=" ")
                print()

        # Pattern 2
        # 1
        # 2 2
        # 3 3 3
        elif user_choice == 2:
            for row in range(1, height + 1):
                for number in range(row):
                    print(row, end=" ")
                print()

        # Pattern 3
        # 5 4 3 2 1
        # 4 3 2 1
        elif user_choice == 3:
            for row in range(height, 0, -1):
                for number in range(row, 0, -1):
                    print(number, end=" ")
                print()

        # Pattern 4
        # 1
        # 1 2 1
        # 1 2 3 2 1
        elif user_choice == 4:
            for row in range(1, height + 1):
                # Increasing numbers
                for number in range(1, row + 1):
                    print(number, end="")
                # Decreasing numbers
                for number in range(row - 1, 0, -1):
                    print(number, end="")
                print()

        else:
            print("Invalid choice! Please select between 1 and 5.")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")