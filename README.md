# Expense Tracker | Project 3

A Python console program that saves expenses to a JSON file, a local MySQL database, or both.

## Setup and run

1. Install Python 3.10 or later, Pipenv (`python -m pip install --user pipenv`), and MAMP or MAMP PRO. Open a Bash terminal in this project folder. On Windows, use Git Bash.
2. Start the servers in MAMP. In `database.yaml`, check the MySQL port, username, and password against your MAMP settings. The included settings use loopback, port 8889, and the local development login `root` / `root`. If your setup uses port 3306 or a different login, edit the settings locally. Keep any personal credentials out of the repository.
3. Install the dependencies in a Pipenv virtual environment and create the database and tables.

   ```bash
   bash build.sh
   ```

4. Start the tracker.

   ```bash
   pipenv run python src/main.py
   ```

To use JSON and CSV while MySQL is offline, run `pipenv sync` once to install the dependencies, then start the tracker normally.

## Try the features

1. Choose **4**, then **1**, confirm, and open `expenses_tracker.json`.
2. Choose **1** to add an expense and **2** to view the list and total.
3. Choose **3** to save. Choose **1** for JSON, **2** for MySQL, or **3** for both. A MySQL save replaces the database's previous expense list after confirmation. Saving the same list twice keeps one copy of the list. When saving to both, the JSON file is written first and remains saved if the database step fails.
4. Choose **4**, then **2**, and confirm to reload the saved MySQL list.
5. Choose **5** to export the current list to CSV. Choose **6** to filter it by category, an inclusive date range, or both. Dates use YYYY-MM-DD. Leave any filter blank to skip it.
6. Choose **7** to exit. The same three save choices are available before exiting.

## Project structure

| Tier | Files | Purpose |
| --- | --- | --- |
| Entry point | `src/main.py` | Defines and calls `main()`, which starts the menu. |
| Presentation | `src/menu.py` | Displays choices and handles input for menu actions. |
| Expense logic | `src/expenses.py` | Validates, filters, and displays expenses. |
| Data access | `src/file_operations.py`, `src/database.py` | Reads and writes files. The `ExpenseDatabase` class reads the YAML connection settings and saves and loads MySQL data. |

In MySQL, `categories.id` is the category primary key and `expenses.category_id` is a foreign key to it. A category can have many expenses. Each expense stores its date, amount, and description. Amounts use DECIMAL with two decimal places. MySQL category names can be up to 150 characters.

## Database scripts

`bash create_database.sh` creates the database and any missing tables. It can be run again without deleting saved expenses. MAMP must be running and the Pipenv dependencies must be installed.

`bash drop_database.sh` asks for confirmation before deleting the entire `expense_tracker` database. Run `bash create_database.sh` afterward to start again with empty tables.


