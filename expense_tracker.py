import json
import os
from datetime import datetime


DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            print("[!] Data file was corrupt. Starting fresh.")
            return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    print("\n--- Add New Expense ---")

    while True:
        amount_input = input("Enter amount (e.g. 250.50): ").strip()
        try:
            amount = float(amount_input)
            if amount <= 0:
                print("  [x] Amount must be greater than zero. Try again.")
                continue
            break
        except ValueError:
            print("  [x] Invalid amount. Please enter a number (e.g. 100 or 49.99).")

    print("\n  Common categories: Food, Transport, Shopping, Bills, Health, Other")
    category = input("Enter category: ").strip().title()
    if not category:
        category = "Other"

    today = datetime.now().strftime("%Y-%m-%d")
    date_input = input(
        f"Enter date (YYYY-MM-DD) [press Enter for today: {today}]: "
    ).strip()

    if date_input == "":
        date = today
    else:
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            date = date_input
        except ValueError:
            print(f"  [!] Invalid date format. Using today's date ({today}).")
            date = today

    description = input("Enter description (optional): ").strip()
    if not description:
        description = "No description"

    new_expense = {
        "id": len(expenses) + 1,
        "amount": round(amount, 2),
        "category": category,
        "date": date,
        "description": description,
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    print(f"\n  [+] Expense of Rs.{amount:.2f} added successfully!")


def show_all_expenses(expenses):
    print("\n--- All Expenses ---")

    if not expenses:
        print("  No expenses found. Add your first expense using option 1!")
        return

    print(f"\n  {'ID':<5} {'Date':<12} {'Category':<15} {'Amount (Rs.)':>12}  Description")
    print("  " + "-" * 65)

    for exp in expenses:
        print(
            f"  {exp['id']:<5} "
            f"{exp['date']:<12} "
            f"{exp['category']:<15} "
            f"Rs.{exp['amount']:>9.2f}  "
            f"{exp['description']}"
        )

    print("  " + "-" * 65)
    print(f"  Total Records: {len(expenses)}")


def calculate_total(expenses):
    print("\n--- Total Expenses ---")

    if not expenses:
        print("  No expenses yet. Add some first using option 1!")
        return

    total = sum(exp["amount"] for exp in expenses)

    print(f"\n  You have {len(expenses)} expense(s) recorded.")
    print(f"  Grand Total: Rs.{total:.2f}")


def filter_by_category(expenses):
    print("\n--- Filter by Category ---")

    if not expenses:
        print("  No expenses to filter. Add some first using option 1!")
        return

    used_categories = sorted(set(exp["category"] for exp in expenses))
    print(f"\n  Available categories: {', '.join(used_categories)}")

    category_input = input("  Enter category to filter by: ").strip().title()

    if not category_input:
        print("  [x] No category entered. Returning to menu.")
        return

    filtered = [
        exp for exp in expenses
        if exp["category"].lower() == category_input.lower()
    ]

    if not filtered:
        print(f"\n  No expenses found for category: '{category_input}'")
        return

    print(f"\n  Results for category: '{category_input}'")
    print(f"\n  {'ID':<5} {'Date':<12} {'Category':<15} {'Amount (Rs.)':>12}  Description")
    print("  " + "-" * 65)

    for exp in filtered:
        print(
            f"  {exp['id']:<5} "
            f"{exp['date']:<12} "
            f"{exp['category']:<15} "
            f"Rs.{exp['amount']:>9.2f}  "
            f"{exp['description']}"
        )

    category_total = sum(exp["amount"] for exp in filtered)
    print("  " + "-" * 65)
    print(f"  {len(filtered)} expense(s)   Category Total: Rs.{category_total:.2f}")


def show_menu():
    print("\n" + "=" * 40)
    print("         EXPENSE TRACKER")
    print("=" * 40)
    print("  1. Add Expense")
    print("  2. View All Expenses")
    print("  3. Calculate Total Expenses")
    print("  4. Filter Expenses by Category")
    print("  5. Exit")
    print("-" * 40)


def main():
    print("\n  Welcome to Expense Tracker!")
    print("  Your data is automatically saved to 'expenses.json'.\n")

    expenses = load_expenses()

    while True:
        show_menu()

        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_all_expenses(expenses)

        elif choice == "3":
            calculate_total(expenses)

        elif choice == "4":
            filter_by_category(expenses)

        elif choice == "5":
            print("\n  Thanks for using Expense Tracker. Goodbye!\n")
            break

        else:
            print(
                f"\n  [x] '{choice}' is not a valid choice. "
                "Please enter a number from 1 to 5."
            )

        input("\n  [Press Enter to continue...]")


if __name__ == "__main__":
    main()
