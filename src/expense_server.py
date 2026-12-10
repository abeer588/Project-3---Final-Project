"""Send the saved expense list to a local socket client."""

# Use the same database class as the console menu.
from argparse import ArgumentParser
import json
import socket

from mysql.connector import Error
from yaml import YAMLError

from database import ExpenseDatabase


def serve(database, port):
    # Listen only on this computer.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", port))
        server.listen(1)
        print(f"Expense server listening on 127.0.0.1:{port}")

        # Send one JSON list per connection.
        while True:
            client, address = server.accept()
            with client:
                try:
                    # Reuse the same database read as the menu.
                    reply = json.dumps(database.load())
                    client.sendall(reply.encode("utf-8"))
                except (Error, YAMLError, OSError, ValueError) as error:
                    # Print the error locally and close this connection.
                    print(f"Could not send expenses: {error}")


def main():
    # Read the YAML path and the local port from the command line.
    parser = ArgumentParser(description="Serve saved expenses on this computer.")
    parser.add_argument("-c", "--configfile", required=True)
    parser.add_argument("-p", "--port", type=int, default=5000)
    args = parser.parse_args()

    # Start serving the saved list.
    try:
        serve(ExpenseDatabase(args.configfile), args.port)
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
