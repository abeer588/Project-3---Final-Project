# Import MySQL tools and the YAML reader.
import mysql.connector
from mysql.connector.pooling import MySQLConnectionPool
import yaml


# Store and retrieve the expense list using MySQL.
class ExpenseDatabase:
    def __init__(self, config_path):
        # Keep the path supplied on the command line.
        self.config_path = config_path

        # Wait until the first MySQL action to create the pool.
        self.pool = None

    def connect(self):
        # Load settings only when a MySQL action needs them.
        if self.pool is None:
            if not self.config_path:
                raise ValueError("Start the program with -c and your YAML file.")

            # Read the user's connection details.
            with open(self.config_path, "r", encoding="utf-8") as config_file:
                settings = yaml.safe_load(config_file)

            # Check the YAML before trying to connect.
            if not isinstance(settings, dict):
                raise ValueError("Enter MySQL settings in the YAML file.")
            for key in ("host", "port", "user", "password", "database"):
                if key not in settings:
                    raise ValueError("Missing MySQL setting: " + key)

            # A single reusable connection is enough for this program.
            self.pool = MySQLConnectionPool(pool_name="tracker", pool_size=1, **settings)

        # Borrow a connection. The with block returns it to the pool.
        return self.pool.get_connection()

    # Replace the saved expense list in one transaction.
    def save(self, expenses):
        with self.connect() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    # Remove old expenses before removing their categories.
                    cursor.execute("DELETE FROM expenses")
                    cursor.execute("DELETE FROM categories")
                    # Remember each category ID while saving this list.
                    category_ids = {}

                    for expense in expenses:
                        category = expense["category"]
                        # Add the category once and reuse its ID.
                        if category not in category_ids:
                            cursor.execute(
                                "INSERT INTO categories (name) VALUES (%s)",
                                (category,),
                            )
                            category_ids[category] = cursor.lastrowid

                        # Write the current expense with its category ID.
                        cursor.execute(
                            "INSERT INTO expenses "
                            "(expense_date, category_id, amount, description) "
                            "VALUES (%s, %s, %s, %s)",
                            (expense["date"], category_ids[category],
                             f"{expense['amount']:.2f}", expense["description"]),
                        )
                # Keep the new list only after every insert succeeds.
                connection.commit()
            except mysql.connector.Error:
                # Restore the old list if a database command fails.
                connection.rollback()
                raise

    # Join the tables and return the same list format used by the JSON file.
    def load(self):
        # Build a list in the same format used by Project 2.
        expenses = []
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT expenses.expense_date, categories.name,
                           expenses.amount, expenses.description
                    FROM expenses
                    JOIN categories ON expenses.category_id = categories.id
                    ORDER BY expenses.id
                """)
                # Convert each MySQL row to an expense dictionary.
                for date, category, amount, description in cursor.fetchall():
                    expenses.append({
                        "date": date.isoformat(),
                        "category": category,
                        "amount": float(amount),
                        "description": description,
                    })
        return expenses
