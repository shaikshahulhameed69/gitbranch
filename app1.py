import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    item = input("Enter item name: ")
    amount = float(input("Enter amount: "))
    expenses.append({"item": item, "amount": amount})
    save_expenses(expenses)
    print(f"Added {item} (₹{amount:.2f}).")

def show_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    total = sum(entry["amount"] for entry in expenses)
    print("\n--- Expense Summary ---")
    for entry in expenses:
        print(f"- {entry['item']}: ₹{entry['amount']:.2f}")
    print(f"Total Spent: ₹{total:.2f}")

expenses = load_expenses()

while True:
    choice = input("\nChoose (add / summary / quit): ").strip().lower()
    if choice == "add":
        add_expense(expenses)
    elif choice == "summary":
        show_summary(expenses)
    elif choice == "quit":
        break
    else:
        print("Invalid choice.")
