# Temperature Converter Program
# This program converts temperatures between Celsius, Fahrenheit, and Kelvin.

while True:
    try:
        # Displaying menu
        print("\n=== TEMPERATURE CONVERTER ===")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Fahrenheit to Kelvin")
        print("6. Kelvin to Fahrenheit")
        print("7. Exit")

        user_choice = int(input("Enter your choice (1-7): "))

        # Exit condition
        if user_choice == 7:
            print("Thank you for using Temperature Converter!")
            break

        # Asking temperature input
        temperature_value = float(input("Enter temperature value: "))

        # Conversion logic based on user choice
        if user_choice == 1:
            result = (temperature_value * 9/5) + 32
            print(f"Result: {result:.2f} °F")

        elif user_choice == 2:
            result = (temperature_value - 32) * 5/9
            print(f"Result: {result:.2f} °C")

        elif user_choice == 3:
            result = temperature_value + 273.15
            print(f"Result: {result:.2f} K")

        elif user_choice == 4:
            result = temperature_value - 273.15
            print(f"Result: {result:.2f} °C")

        elif user_choice == 5:
            result = (temperature_value - 32) * 5/9 + 273.15
            print(f"Result: {result:.2f} K")

        elif user_choice == 6:
            result = (temperature_value - 273.15) * 9/5 + 32
            print(f"Result: {result:.2f} °F")

        else:
            print("Invalid choice! Please select between 1 and 7.")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")

    except Exception:
        print("Something went wrong. Please try again.")# Temperature Converter Program
# This program converts temperatures between Celsius, Fahrenheit, and Kelvin.

while True:
    try:
        # Displaying menu
        print("\n=== TEMPERATURE CONVERTER ===")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Fahrenheit to Kelvin")
        print("6. Kelvin to Fahrenheit")
        print("7. Exit")

        user_choice = int(input("Enter your choice (1-7): "))

        # Exit condition
        if user_choice == 7:
            print("Thank you for using Temperature Converter!")
            break

        # Asking temperature input
        temperature_value = float(input("Enter temperature value: "))

        # Conversion logic based on user choice
        if user_choice == 1:
            result = (temperature_value * 9/5) + 32
            print(f"Result: {result:.2f} °F")

        elif user_choice == 2:
            result = (temperature_value - 32) * 5/9
            print(f"Result: {result:.2f} °C")

        elif user_choice == 3:
            result = temperature_value + 273.15
            print(f"Result: {result:.2f} K")

        elif user_choice == 4:
            result = temperature_value - 273.15
            print(f"Result: {result:.2f} °C")

        elif user_choice == 5:
            result = (temperature_value - 32) * 5/9 + 273.15
            print(f"Result: {result:.2f} K")

        elif user_choice == 6:
            result = (temperature_value - 273.15) * 9/5 + 32
            print(f"Result: {result:.2f} °F")

        else:
            print("Invalid choice! Please select between 1 and 7.")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")

    except Exception:
        print("Something went wrong. Please try again.")