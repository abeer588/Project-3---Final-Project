"""Start Abeer's Expense Tracker."""

# Read command-line options and start the menu.
from argparse import ArgumentParser
from menu import run_menu


def main():
    # Let the user choose the YAML file. File features work without it.
    parser = ArgumentParser(description="Start the Expense Tracker.")
    parser.add_argument("-c", "--configfile", help="Path to the MySQL YAML settings.")
    args = parser.parse_args()

    # Pass the selected path to the menu.
    run_menu(args.configfile)


if __name__ == "__main__":
    main()
