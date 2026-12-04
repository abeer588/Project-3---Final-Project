#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

pipenv install
bash create_database.sh
