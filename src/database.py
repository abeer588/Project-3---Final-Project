from decimal import Decimal
from pathlib import Path

import mysql.connector
import yaml


# Store and retrieve the expense list using MySQL.
class ExpenseDatabase:
    # Read the connection settings and open a MySQL connection.
    def connect(self, use_database=True):
        config_path = Path(__file__).resolve().parent.parent / "database.yaml"
        with open(config_path, encoding="utf-8") as config_file:
            settings = yaml.safe_load(config_file)

        if not isinstance(settings, dict):
            raise ValueError("Enter the MySQL settings in database.yaml.")
        for key in ("host", "port", "user", "password"):
            if key not in settings:
                raise ValueError("Missing setting in database.yaml: " + key)

        database_name = None
        if use_database:
            database_name = "expense_tracker"
        return mysql.connector.connect(
            host=settings["host"],
            port=settings["port"],
            user=settings["user"],
            password=settings["password"],
            database=database_name,
            sql_mode="STRICT_ALL_TABLES,NO_ZERO_DATE,NO_ZERO_IN_DATE",
            connection_timeout=5,
        )

    # Create the database and its two related tables.
    def create(self):
        with self.connect(False) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "CREATE DATABASE IF NOT EXISTS expense_tracker "
                    "CHARACTER SET utf8mb4 COLLATE utf8mb4_bin"
                )
                cursor.execute("USE expense_tracker")
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(150) COLLATE utf8mb4_bin NOT NULL UNIQUE
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
                """)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS expenses (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        expense_date DATE NOT NULL,
                        category_id INT NOT NULL,
                        amount DECIMAL(14, 2) NOT NULL,
                        description TEXT NOT NULL,
                        FOREIGN KEY (category_id) REFERENCES categories(id)
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
                """)

    # Remove the database and its saved expenses.
    def drop(self):
        with self.connect(False) as connection:
            with connection.cursor() as cursor:
                cursor.execute("DROP DATABASE IF EXISTS expense_tracker")

    # Replace the saved expense list in one transaction.
    def save(self, expenses):
        with self.connect() as connection:
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM expenses")
                    cursor.execute("DELETE FROM categories")
                    category_ids = {}

                    for expense in expenses:
                        category = expense["category"]
                        if category not in category_ids:
                            cursor.execute(
                                "INSERT INTO categories (name) VALUES (%s)",
                                (category,),
                            )
                            category_ids[category] = cursor.lastrowid

                        cursor.execute(
                            "INSERT INTO expenses "
                            "(expense_date, category_id, amount, description) "
                            "VALUES (%s, %s, %s, %s)",
                            (expense["date"], category_ids[category],
                             Decimal(str(expense["amount"])), expense["description"]),
                        )
                connection.commit()
            except mysql.connector.Error:
                connection.rollback()
                raise

    # Join the tables and return the same list format used by the JSON file.
    def load(self):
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
                for date, category, amount, description in cursor:
                    expenses.append({
                        "date": date.isoformat(),
                        "category": category,
                        "amount": float(amount),
                        "description": description,
                    })
        return expenses
