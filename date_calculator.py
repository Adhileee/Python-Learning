"""Date difference and future/past date calculations."""

from datetime import date, timedelta


def run_date_calculator():
    print("\n--- DATE CALCULATOR ---")
    print("1. Days between two dates")
    print("2. Find a date after/before a number of days")
    choice = input("Choose (1-2): ").strip()

    try:
        if choice == "1":
            first = date.fromisoformat(input("First date (YYYY-MM-DD): ").strip())
            second = date.fromisoformat(input("Second date (YYYY-MM-DD): ").strip())
            print(f"Days between: {abs((second - first).days)}")
        elif choice == "2":
            start = date.fromisoformat(input("Starting date (YYYY-MM-DD): ").strip())
            days = int(input("Number of days (use negative for the past): "))
            print("Resulting date:", start + timedelta(days=days))
        else:
            print("Choose 1 or 2.")
    except ValueError:
        print("Invalid date or number. Use YYYY-MM-DD for dates.")
