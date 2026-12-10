# Use the standard library modules for CSV and JSON.
import csv
import json

from expenses import valid_amount, valid_date


# Save all expenses to a JSON file.
def save_expenses(expenses, filename):
    with open(filename, "w", encoding="utf-8") as file:
        # Turn the list into JSON text and write it to the file.
        file.write(json.dumps(expenses))


# Open a JSON file and check its expense data.
def load_expenses(filename):
    with open(filename, "r", encoding="utf-8") as file:
        # Turn the saved JSON text back into a list.
        expenses = json.loads(file.read())
    # Check that the file contains a list.
    if not isinstance(expenses, list):
        raise ValueError("The file must contain a list of expenses.")
    # Process one expense at a time.
    for expense in expenses:
        if not isinstance(expense, dict):
            raise ValueError("Each expense must be a dictionary.")
        # Check that all four fields are present.
        if set(expense) != {"date", "category", "amount", "description"}:
            raise ValueError("An expense has missing or extra fields.")
        # Check the saved date.
        if not valid_date(expense["date"]):
            raise ValueError("An expense has an invalid date.")
        # Check that the category is text and has a name.
        if not isinstance(expense["category"], str) or not expense["category"].strip():
            raise ValueError("An expense has an invalid category.")
        # Make sure the amount is a number.
        if isinstance(expense["amount"], bool) or not isinstance(expense["amount"], (int, float)):
            raise ValueError("An expense amount must be a number.")
        # Check the amount using the same rule as the menu.
        if not valid_amount(expense["amount"]):
            raise ValueError("An expense has an invalid amount.")
        # Check that the description is text.
        if not isinstance(expense["description"], str):
            raise ValueError("An expense has an invalid description.")
    # Give the menu the checked list.
    return expenses


# Export the displayed fields to a CSV file for Excel.
def export_csv(expenses, filename):
    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        # Use the CSV writer to handle commas and quotes.
        writer = csv.writer(file)
        # Set the column names.
        fields = ["date", "category", "amount", "description"]
        # Write the heading row.
        writer.writerow(fields)
        # Process one expense at a time.
        for expense in expenses:
            # Write the four values in the current expense.
            writer.writerow([expense["date"], expense["category"],
                             f"{expense['amount']:.2f}", expense["description"]])
