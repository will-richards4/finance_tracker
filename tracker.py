import json
from datetime import datetime
from pathlib import Path

FILENAME = "expenses.json"

def load_expenses():
    if not Path(FILENAME).exists():
        return []
    with open(FILENAME, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(FILENAME, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses):
    print("\n--- Add Expense ---")
    category = input("Category (e.g., Food, Rent, Travel): ").strip()

    while True:
        amt_str = input("Amount (e.g., 12.50): ").strip()
        try:
            amount = float(amt_str)
            break
        except ValueError:
            print("Please enter a valid number for amount.")

    date = input("Date (YYYY-MM-DD) or leave blank for today: ").strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    entry = {"date": date, "category": category, "amount": amount}
    expenses.append(entry)
    save_expenses(expenses)
    print("✅ Expense added.")

def view_expenses(expenses):
    print("\n--- All Expenses ---")
    if not expenses:
        print("(none yet)")
        return
    for e in expenses:
        print(f"{e['date']}  |  {e['category']:<10}  ${e['amount']:.2f}")

def view_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"\n--- Total ---\n${total:.2f}")

def main():
    expenses = load_expenses()
    while True:
        print("\n=== Finance Tracker ===")
        print("1) Add expense")
        print("2) View expenses")
        print("3) View total")
        print("4) Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try 1-4.")

if __name__ == "__main__":
    main()