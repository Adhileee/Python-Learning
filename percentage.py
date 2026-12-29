"""Percentage, discount and GST helpers."""


def run_percentage_tools():
    print("\n--- PERCENTAGE TOOLS ---")
    print("1. Find X% of an amount")
    print("2. Calculate discount price")
    print("3. Add GST to a price")
    choice = input("Choose (1-3): ").strip()

    try:
        amount = float(input("Amount (₹): "))
        rate = float(input("Percentage (%): "))
        if amount < 0 or rate < 0:
            print("Amount and percentage must not be negative.")
            return

        if choice == "1":
            print(f"{rate:g}% of ₹{amount:.2f} = ₹{amount * rate / 100:.2f}")
        elif choice == "2":
            discount = amount * rate / 100
            print(f"Discount: ₹{discount:.2f}")
            print(f"Final price: ₹{amount - discount:.2f}")
        elif choice == "3":
            tax = amount * rate / 100
            print(f"GST amount: ₹{tax:.2f}")
            print(f"Price including GST: ₹{amount + tax:.2f}")
        else:
            print("Choose 1, 2 or 3.")
    except ValueError:
        print("Please enter valid numbers.")
