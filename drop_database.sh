#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

read -r -p "Delete expense_tracker and all its saved expenses? (y/n): " answer
if [ "$answer" = "y" ]; then
    PYTHONPATH=src pipenv run python -c 'from database import ExpenseDatabase; ExpenseDatabase().drop()'
    echo "Database dropped."
fi
