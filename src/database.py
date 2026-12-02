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
