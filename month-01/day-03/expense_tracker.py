import json

FILENAME = "expenses.json"
expenses = []

# Bonus: Load existing expenses if the file already exists
try:
    with open(FILENAME, "r") as file:
        expenses = json.load(file)
    print(f"Loaded {len(expenses)} saved expense(s) from {FILENAME}.")
except FileNotFoundError:
    print("No saved expense file found. Starting fresh!")
except json.JSONDecodeError:
    print("Could not read saved file. Starting with an empty list.")

# Main menu loop
while True:
    print("\n--- Expense Tracker Menu ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Show Total & Highest Expense")
    print("4. Save & Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        item = input("Enter item name: ").strip()
        category = input("Enter category (e.g., Food, Travel, Study): ").strip()

        # Validate amount input so the program doesn't crash on invalid numbers
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
                continue
        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

        expense = {
            "item": item,
            "category": category,
            "amount": amount
        }
        expenses.append(expense)
        print(f"Added: {item} ({category}) - {amount:.2f}")

    elif choice == "2":
        if not expenses:
            print("\nNo expenses recorded yet.")
        else:
            print("\n--- All Expenses ---")
            for index, exp in enumerate(expenses, start=1):
                print(f"{index}. {exp['item']} | Category: {exp['category']} | Amount: {exp['amount']:.2f}")

    elif choice == "3":
        if not expenses:
            print("\nNo expenses recorded yet.")
        else:
            total = 0
            highest = expenses[0]

            for exp in expenses:
                total += exp["amount"]
                if exp["amount"] > highest["amount"]:
                    highest = exp

            print(f"\nTotal Spent: {total:.2f}")
            print(f"Highest Expense: {highest['item']} ({highest['category']}) - {highest['amount']:.2f}")

    elif choice == "4":
        with open(FILENAME, "w") as file:
            json.dump(expenses, file, indent=4)
        print(f"\nSaved {len(expenses)} expense(s) to {FILENAME}. Goodbye!")
        break

    else:
        print("\nInvalid choice. Please enter a number between 1 and 4.")