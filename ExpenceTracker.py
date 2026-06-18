import csv
import json
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
JSON_FILE = "expenses.json"


def initialize_files():

    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

    if not os.path.exists(JSON_FILE):
        with open(JSON_FILE, "w") as file:
            json.dump([], file)


def add_expense():

    category = input("Enter Category: ")

    try:
        amount = float(input("Enter Amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    description = input("Enter Description: ")

    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Description": description
    }

    with open(JSON_FILE, "r") as file:
        data = json.load(file)

    data.append(expense)

    with open(JSON_FILE, "w") as file:
        json.dump(data, file, indent=4)

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            date,
            category,
            amount,
            description
        ])

    print("Expense Added Successfully!")


def view_expenses():

    with open(JSON_FILE, "r") as file:
        expenses = json.load(file)

    if not expenses:
        print("\nNo Expenses Found.\n")
        return

    print("\n========== EXPENSES ==========\n")

    for expense in expenses:
        print(
            f"Date: {expense['Date']} | "
            f"Category: {expense['Category']} | "
            f"Amount: ₹{expense['Amount']} | "
            f"Description: {expense['Description']}"
        )


def total_expense():

    with open(JSON_FILE, "r") as file:
        expenses = json.load(file)

    total = sum(exp["Amount"] for exp in expenses)

    print(f"\nTotal Expense = ₹{total:.2f}")


def category_summary():

    with open(JSON_FILE, "r") as file:
        expenses = json.load(file)

    summary = {}

    for exp in expenses:

        category = exp["Category"]

        if category not in summary:
            summary[category] = 0

        summary[category] += exp["Amount"]

    print("\n===== CATEGORY SUMMARY =====\n")

    for category, amount in summary.items():
        print(f"{category}: ₹{amount:.2f}")


def monthly_summary():

    with open(JSON_FILE, "r") as file:
        expenses = json.load(file)

    summary = {}

    for exp in expenses:

        month = exp["Date"][:7]

        if month not in summary:
            summary[month] = 0

        summary[month] += exp["Amount"]

    print("\n===== MONTHLY SUMMARY =====\n")

    for month, amount in summary.items():
        print(f"{month}: ₹{amount:.2f}")


def menu():

    initialize_files()

    while True:

        print("\n")
        print("===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Monthly Summary")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expense()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            monthly_summary()

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    menu()