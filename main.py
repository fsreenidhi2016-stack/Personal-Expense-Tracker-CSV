import csv
import os
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(FIELDS)


# Add Expense
def add_expense():
    print("\n--- Add Expense ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Try again.")

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty!")
        return

    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount > 0:
                break
            print("Amount must be positive!")
        except ValueError:
            print("Enter a valid amount!")

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow({
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        })

    print("Expense added successfully!")


# View All Expenses
def view_expenses():
    print("\n--- All Expenses ---")

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print("No expenses found.")
        return

    for row in rows:
        print(row)


# Filter Expenses
def filter_expenses():
    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice: ")

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            row for row in rows
            if row["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        filtered = [
            row for row in rows
            if row["date"].startswith(month)
        ]

    else:
        print("Invalid choice!")
        return

    if filtered:
        for row in filtered:
            print(row)
    else:
        print("No matching expenses found.")


# Expense Summary
def expense_summary():
    totals = {}
    grand_total = 0
    biggest = None

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("No expenses available.")
        return

    for row in rows:
        amount = float(row["amount"])
        category = row["category"]

        totals[category] = totals.get(category, 0) + amount
        grand_total += amount

        if biggest is None or amount > float(biggest["amount"]):
            biggest = row

    print("\n--- Expense Summary ---")

    for category, total in totals.items():
        print(category, ":", round(total, 2))

    print("Grand Total:", round(grand_total, 2))
    print("Biggest Expense:", biggest["description"],
          "-", biggest["amount"])


# Main Program
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


main()
