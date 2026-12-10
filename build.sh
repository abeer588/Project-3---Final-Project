#!/usr/bin/env bash

# Run from the folder containing Pipfile.
case "$1" in
    --install)
        # Install the packages in the virtual environment.
        pipenv install
        ;;
    --runmain)
        # Pass the remaining options to main.py.
        shift
        pipenv run python src/main.py "$@"
        ;;
    *)
        echo "Use bash build.sh --install or bash build.sh --runmain [-c YAML_FILE]"
        ;;
esac
