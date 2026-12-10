#!/usr/bin/env bash

# Run from the project folder. Stop if database creation fails.
mysql "$@" < database/create_database.sql || exit 1

# Create the two tables after creating the database.
mysql "$@" < database/create_tables.sql
