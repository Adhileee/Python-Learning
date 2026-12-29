"""A small expense tracker that saves entries to expenses.csv."""

import csv
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]


def add_expense():
    try:
        amount = float(input("Amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    category = input("Category (food, travel, bills, etc.): ").strip() or "Other"
    description = input("Description: ").strip() or "-"
    new_file = not DATA_FILE.exists()

    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow({
            "date": date.today().isoformat(),
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}",
        })
    print("Expense saved.")


def show_summary():
    if not DATA_FILE.exists():
        print("No expenses recorded yet.")
        return

    total = 0.0
    print("\nDate        Category       Amount       Description")
    print("-" * 62)
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            amount = float(row["amount"])
            total += amount
            print(f'{row["date"]:<11} {row["category"]:<14} ₹{amount:>9.2f}   {row["description"]}')
    print("-" * 62)
    print(f"Total expenses: ₹{total:.2f}")


def run_expense_tracker():
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add expense")
    print("2. View expenses and total")
    choice = input("Choose (1-2): ").strip()
    if choice == "1":
        add_expense()
    elif choice == "2":
        show_summary()
    else:
        print("Choose 1 or 2.")
