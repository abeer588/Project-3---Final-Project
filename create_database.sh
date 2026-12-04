#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

PYTHONPATH=src pipenv run python -c 'from database import ExpenseDatabase; ExpenseDatabase().create()'
echo "Database and tables are ready."
