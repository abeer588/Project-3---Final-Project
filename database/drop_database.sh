#!/usr/bin/env bash

# Run from the project folder. This deletes the database immediately.
mysql "$@" < database/drop_database.sql
