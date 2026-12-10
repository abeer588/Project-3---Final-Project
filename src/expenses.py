# Use the calendar to check dates.
from datetime import datetime


# Check that a date uses YYYY-MM-DD.
def valid_date(date_text):
    try:
        # Check whether the date exists.
        date = datetime.strptime(date_text, "%Y-%m-%d")
        return date.date().isoformat() == date_text
    except (ValueError, TypeError):
        return False


# Check that an amount is positive and has at most two decimal places.
def valid_amount(amount_text):
    try:
        amount = float(amount_text)
    except (TypeError, ValueError, OverflowError):
        return False

    # Reject zero, negative values, and special values such as infinity.
    if not amount > 0 or str(amount) == "inf":
        return False

    # Check whether displaying two decimal places changes the amount.
    return amount == float(f"{amount:.2f}")


# Ask for an expense and add it to the list.
def add_expense(expenses):
    # Read the date first.
    date = input("Date (YYYY-MM-DD): ").strip()
    if not valid_date(date):
        print("Invalid date. Expense was not added.")
        return
    # Read the category and require a name.
    category = input("Category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    # Read the cost before creating the record.
    amount = input("Amount: ").strip()
    if not valid_amount(amount):
        print("Enter a positive amount with at most two decimal places.")
        return
    # Read the description.
    description = input("Description: ").strip()
    # Store the four values in a dictionary.
    expenses.append({"date": date, "category": category,
                     "amount": float(amount), "description": description})
    print("Expense added. Choose Save to keep it in a file.")


# Print expenses in a table with a total.
def show_expenses(expenses):
    # Show a message for an empty list.
    if not expenses:
        print("\nNo expenses found.")
        return
    # Draw a line around the table.
    line = "-" * 79
    print("\n" + line)
    print(f"{'Date':<10} | {'Category':<16} | {'Amount':>12} | Description")
    print(line)
    # Start the total at zero.
    total = 0.0
    # Check each expense one at a time.
    for expense in expenses:
        amount = expense["amount"]
        date = expense["date"]
        category = expense["category"]
        description = expense["description"]
        print(f"{date:<10} | {category:<16} | {amount:>12.2f} | {description}")
        # Add the current amount to the total.
        total += amount
    print(line)
    print(f"Expenses: {len(expenses)}    Total: {total:.2f}")


# Find expenses that match the dates and category.
def filter_expenses(expenses, start_date="", end_date="", category=""):
    # Store the matching expenses here.
    results = []
    # Check each expense one at a time.
    for expense in expenses:
        # Skip dates before the start date.
        if start_date and expense["date"] < start_date:
            continue
        # Skip dates after the end date.
        if end_date and expense["date"] > end_date:
            continue
        # Ignore capitalization when matching the category.
        if category and expense["category"].lower() != category.lower():
            continue
        # Keep the expense if it passes all filters.
        results.append(expense)
    # Give the menu the matching list.
    return results
