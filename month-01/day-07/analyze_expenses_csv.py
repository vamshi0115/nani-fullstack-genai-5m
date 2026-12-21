import csv
from collections import defaultdict

FILENAME = "expenses.csv"


def analyze_expenses(filename):
  total_spent = 0.0
  category_totals = defaultdict(float)
  highest_expense = None

  try:
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
      reader = csv.DictReader(file)

      for row in reader:
        item = row["item"].strip()
        category = row["category"].strip()
        amount = float(row["amount"])

        total_spent += amount
        category_totals[category] += amount

        if highest_expense is None or amount > highest_expense["amount"]:
          highest_expense = {
              "item": item,
              "category": category,
              "amount": amount,
          }

  except FileNotFoundError:
    print(f"Error: '{filename}' was not found. Please check the file path.")
    return
  except KeyError as e:
    print(
        f"Error: Missing expected column {e} in CSV. Check your header names."
    )
    return
  except ValueError:
    print("Error: Found a non-numeric value in the 'amount' column.")
    return

  if highest_expense is None:
    print("No expense records found in the file.")
    return

  # Print summary
  print(f"Total Spent Overall: ₹{total_spent:.2f}\n")

  print("Total Spent per Category (Highest to Lowest):")
  sorted_categories = sorted(
      category_totals.items(), key=lambda x: x[1], reverse=True
  )
  for category, amount in sorted_categories:
    print(f"  - {category}: ₹{amount:.2f}")

  print(
      f"\nHighest Single Expense: {highest_expense['item']} "
      f"({highest_expense['category']}) - ₹{highest_expense['amount']:.2f}"
  )


if __name__ == "__main__":
  analyze_expenses(FILENAME)