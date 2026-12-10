# Abeer’s Expense Tracker | Project 3

Project 3 extends the numbered menu from Project 2. It keeps the same expense fields, JSON and CSV files, and date and category filters. It adds MySQL save and open options.

## Set up and run

Use a Bash terminal in the project folder. On Windows, use Git Bash.

1. Start MySQL in MAMP. Make sure the MAMP `mysql` client is available in your terminal.
2. Create the database and tables. Adjust the port and user to match MAMP. The MySQL client may prompt for its password.

   ```bash
   bash database/initialize_database.sh -h 127.0.0.1 -P 8889 -u root -p
   ```

3. To add the Project 2 sample expenses, run the SQL below once on empty tables. The sample total is 3300.00.

   ```bash
   mysql -h 127.0.0.1 -P 8889 -u root -p < database/insert_test_data.sql
   ```

4. Copy the example YAML and fill in your MAMP settings. Install the required packages using Pipenv, then pass the YAML path to the tracker.

   ```bash
   cp config/database.example.yaml config/database.yaml
   bash build.sh --install
   bash build.sh --runmain -c config/database.yaml
   ```

   For JSON and CSV only, use `bash build.sh --runmain`.

## Use the numbered menu

- **1** adds an expense, and **2** displays the list and total.
- **3** saves to JSON, MySQL, or both. A confirmed MySQL save replaces the saved list.
- **4** opens JSON or MySQL. To open the original sample, choose JSON and enter `samples/expenses_tracker.json`.
- **5** exports CSV. The sample CSV is in `samples/tracker.csv`.
- **6** filters by date range, category, or both. Use YYYY-MM-DD and leave any unused filter blank.
- **7** exits and offers to save first.

## Drop the database

This command deletes the database and its saved expenses immediately. Use it from the project folder with a MySQL client configured to connect to MAMP.

```bash
bash database/drop_database.sh
```

The setup and drop scripts use the MySQL client and run independently of Python and Pipenv.

## Local socket server

`src/expense_server.py` sends one JSON list of saved expenses when a client connects to `127.0.0.1`. Start it in a separate terminal with the same YAML settings. Press Ctrl+C to stop it.

```bash
pipenv run python src/expense_server.py -c config/database.yaml
```

## Project files

- `src/main.py` reads the configuration path and starts the menu.
- `src/menu.py` handles menu choices.
- `src/expenses.py` and `src/file_operations.py` contain the Project 2 expense and file functions.
- `src/database.py` contains the `ExpenseDatabase` class, connection pool, and prepared cursor for database writes.
- `database/`, `config/`, and `samples/` hold the scripts, example YAML, and sample files.
