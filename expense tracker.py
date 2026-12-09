import csv
import os

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Category", "Amount", "Note"])

def add_expense():
    category = input("Enter category (Food/Travel/Books/Other): ").strip()
    try:
        amount = float(input("Enter amount (₹): "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    note = input("Enter short note: ").strip()

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([category, amount, note])
    print("Expense added successfully!\n")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    total = 0
    print("\n--- Your Expenses ---")
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header
        for row in reader:
            if row:
                print(f"Category: {row[0]} | Amount: ₹{row[1]} | Note: {row[2]}")
                total += float(row[1])
    print(f"---------------------\nTotal Spent: ₹{total:.2f}\n")

def main():
    initialize_file()
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if _name_ == "_main_":
    main()