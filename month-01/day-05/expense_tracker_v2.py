import json

FILENAME = "expenses.json"


def load_expenses(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(filename, expenses):
    with open(filename, "w") as f:
        json.dump(expenses, f, indent=4)
    print(f"Saved to {filename}.")


def add_expense(expenses):
    item = input("Item: ").strip()
    category = input("Category (Food, Travel, Study): ").strip()

    try:
        amount = float(input("Amount: "))
        if amount < 0:
            print("Amount can't be negative.")
            return
    except ValueError:
        print("Enter a valid number.")
        return

    expenses.append({
        "item": item,
        "category": category,
        "amount": amount
    })
    print("Expense added.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['item']} - {exp['category']} - {exp['amount']:.2f}")


def show_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    total = 0
    highest = expenses[0]
    cat_totals = {}

    for exp in expenses:
        amt = exp["amount"]
        cat = exp["category"]

        total += amt
        if amt > highest["amount"]:
            highest = exp

        if cat in cat_totals:
            cat_totals[cat] += amt
        else:
            cat_totals[cat] = amt

    print("\n--- Summary ---")
    print(f"Total spent: {total:.2f}")
    print(f"Highest: {highest['item']} ({highest['amount']:.2f})")
    print("\nBy category:")
    for cat, amt in cat_totals.items():
        print(f"{cat}: {amt:.2f}")


def search_by_category(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    search = input("Enter category to search: ").strip().lower()
    found = False

    print(f"\n--- Expenses in '{search}' ---")
    for i, exp in enumerate(expenses, 1):
        if exp["category"].lower() == search:
            print(f"{i}. {exp['item']} - {exp['category']} - {exp['amount']:.2f}")
            found = True

    if not found:
        print("No expenses found in that category.")


def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses(expenses)
    try:
        num = int(input("\nEnter expense number to delete: "))
        if 1 <= num <= len(expenses):
            removed = expenses.pop(num - 1)
            print(f"Deleted: {removed['item']} ({removed['amount']:.2f})")
        else:
            print("Invalid number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    expenses = load_expenses(FILENAME)

    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Summary")
        print("4. Search by Category")
        print("5. Delete Expense")
        print("6. Save & Exit")

        choice = input("Pick an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            search_by_category(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            save_expenses(FILENAME, expenses)
            break
        else:
            print("Invalid option, try 1-6.")


if __name__ == "__main__":
    main()