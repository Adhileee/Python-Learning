"""Common length, weight and temperature conversions."""


def run_unit_converter():
    print("\n--- UNIT CONVERTER ---")
    print("1. Kilometres to miles")
    print("2. Kilograms to pounds")
    print("3. Celsius to Fahrenheit")
    print("4. Centimetres to inches")
    choice = input("Choose (1-4): ").strip()

    try:
        value = float(input("Enter value: "))
        if choice == "1":
            print(f"{value:g} km = {value * 0.621371:.3f} miles")
        elif choice == "2":
            print(f"{value:g} kg = {value * 2.20462:.3f} lb")
        elif choice == "3":
            print(f"{value:g}°C = {(value * 9 / 5) + 32:.2f}°F")
        elif choice == "4":
            print(f"{value:g} cm = {value / 2.54:.3f} inches")
        else:
            print("Choose a number from 1 to 4.")
    except ValueError:
        print("Please enter a valid number.")
