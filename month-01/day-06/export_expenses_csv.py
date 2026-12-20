import csv
import json
import os
INPUT_FILE = "expenses.json"
OUTPUT_FILE = "expenses.csv"
def load_expenses(filepath):
    if not os.path.exists(filepath):
        print(f"Couldn't find '{filepath}'. Make sure the file is in the same folder.")
        return None
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"'{filepath}' isn't valid JSON—check for missing commas or quotes.")
        return None
def export_to_csv(expenses, output_file):
    total = 0.0
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["item", "category", "amount"])
        for entry in expenses:
            item = entry.get("item", "")
            category = entry.get("category", "")
            amount = float(entry.get("amount", 0))
            writer.writerow([item, category, amount])
            total += amount
    return len(expenses), total
def main():
    expenses = load_expenses(INPUT_FILE)
    if not expenses:
        if expenses == []:
            print("No expenses in the file to export.")
        return
    count, total_spent = export_to_csv(expenses, OUTPUT_FILE)
    print(f"Done! Exported {count} rows to {OUTPUT_FILE}.")
    print(f"Total spent: {total_spent:.2f}")
if __name__ == "__main__":
    main()