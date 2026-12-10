from mysql.connector import Error
from yaml import YAMLError

from database import ExpenseDatabase
from expenses import add_expense, filter_expenses, show_expenses, valid_date
from file_operations import export_csv, load_expenses, save_expenses


# Print the choices available to the user.
def show_menu():
    print("\nExpense Tracker")
    print("1. Add expense")
    print("2. Show all expenses")
    print("3. Save expenses")
    print("4. Open saved expenses")
    print("5. Export expenses to CSV")
    print("6. Filter expenses")
    print("7. Exit")


# Ask where to save the expense list and write it as JSON.
def save_to_file(expenses):
    filename = input("JSON filename: ").strip()
    save_expenses(expenses, filename)
    print(f"Saved {len(expenses)} expense(s) to {filename}.")


# Ask whether to save to a JSON file, MySQL, or both.
def save_list(expenses, database):
    print("1. JSON file")
    print("2. MySQL database")
    print("3. Both")
    # Read the save choice.
    destination = input("Save to: ").strip()

    if destination not in ("1", "2", "3"):
        raise ValueError("Choose 1, 2, or 3.")

    # Write the file first if both were selected.
    if destination in ("1", "3"):
        save_to_file(expenses)
    # Ask before replacing the saved database list.
    if destination in ("2", "3"):
        answer = input("Replace the saved MySQL list? (y/n): ").strip().lower()
        if answer != "y":
            print("MySQL save canceled.")
            return False

        database.save(expenses)
        print(f"Saved {len(expenses)} expense(s) to MySQL.")

    return True


# Open expenses from a JSON file or MySQL.
def open_list(expenses, database):
    print("1. JSON file")
    print("2. MySQL database")
    # Read the location of the saved list.
    source = input("Open from: ").strip()

    if source not in ("1", "2"):
        raise ValueError("Choose 1 or 2.")

    answer = input("Replace the current list? (y/n): ").strip().lower()
    if answer != "y":
        return expenses

    # Keep using the Project 2 JSON loader.
    if source == "1":
        filename = input("JSON filename: ").strip()
        loaded = load_expenses(filename)
        print(f"Opened {len(loaded)} expense(s) from {filename}.")
    else:
        loaded = database.load()
        print(f"Opened {len(loaded)} expense(s) from MySQL.")

    return loaded


# Ask for a CSV filename and export all expenses for Excel.
def export_to_file(expenses):
    filename = input("CSV filename: ").strip()
    export_csv(expenses, filename)
    print(f"Exported {len(expenses)} expense(s) to {filename}.")


# Ask for optional dates and a category, then print matching expenses.
def show_filtered_expenses(expenses):
    start = input("Start date (YYYY-MM-DD, blank for any): ").strip()
    end = input("End date (YYYY-MM-DD, blank for any): ").strip()
    category = input("Category (blank for any): ").strip()

    if (start and not valid_date(start)) or (end and not valid_date(end)):
        print("Invalid date. Use YYYY-MM-DD.")
        return
    if start and end and start > end:
        print("Start date must be before or equal to end date.")
        return

    # Find and print the matching list.
    matches = filter_expenses(expenses, start, end, category)
    show_expenses(matches)


# Keep showing the menu and run the action the user chooses.
def run_menu(config_path):
    # Start with an empty list and the chosen configuration path.
    expenses = []
    database = ExpenseDatabase(config_path)
    # Keep showing the menu until the user exits.
    while True:
        show_menu()
        # Read the next menu number.
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                add_expense(expenses)
            elif choice == "2":
                show_expenses(expenses)
            elif choice == "3":
                save_list(expenses, database)
            # Replace the list only after loading succeeds.
            elif choice == "4":
                expenses = open_list(expenses, database)
            elif choice == "5":
                export_to_file(expenses)
            elif choice == "6":
                show_filtered_expenses(expenses)
            elif choice == "7":
                answer = input("Save before exiting? (y/n): ").strip().lower()
                if answer == "y" and not save_list(expenses, database):
                    continue
                print("Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 7.")
        # Show errors and return to the menu.
        except (OSError, ValueError, Error, YAMLError) as error:
            print(f"Could not complete that action: {error}")
