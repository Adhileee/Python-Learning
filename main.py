"""Daily Utility Toolkit - a collection of practical everyday tools."""

from calculator import run_calculator
from percentage import run_percentage_tools
from expense_tracker import run_expense_tracker
from time_calculator import run_time_calculator
from unit_converter import run_unit_converter
from date_calculator import run_date_calculator


def show_menu():
    print("\n" + "=" * 46)
    print("             DAILY UTILITY TOOLKIT")
    print("=" * 46)
    print("  1. Smart calculator")
    print("  2. Percentage, discount and GST")
    print("  3. Expense tracker")
    print("  4. Working-hours calculator")
    print("  5. Unit converter")
    print("  6. Date calculator")
    print("  7. Exit")
    print("=" * 46)


def main():
    tools = {
        "1": run_calculator,
        "2": run_percentage_tools,
        "3": run_expense_tracker,
        "4": run_time_calculator,
        "5": run_unit_converter,
        "6": run_date_calculator,
    }

    while True:
        show_menu()
        choice = input("Choose a tool (1-7): ").strip()

        if choice == "7":
            print("\nThanks for using Daily Utility Toolkit. Goodbye!")
            break
        elif choice in tools:
            tools[choice]()
            input("\nPress Enter to return to the main menu...")
        else:
            print("Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()
