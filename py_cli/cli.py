import argparse
from typing import List, Optional


def main(argv: Optional[List[str]] = None) -> int:
    """
    The main function for the command-line interface (CLI) application.

    This function parses command-line arguments, handles subcommands,
    and executes the corresponding logic.

    Args:
        argv: A list of strings representing the command-line arguments.
              If None, sys.argv[1:] will be used. This is useful for testing.

    Returns:
        An integer exit code. 0 for success, non-zero for errors.
    """
    # 1. Create the top-level parser
    # This is the primary parser for your application.
    parser = argparse.ArgumentParser(
        prog="py_cli",  # The name of the program to display in help messages
        description="A template CLI application with subcommands.",
    )

    # 2. Add subparsers to handle different commands
    subparsers = parser.add_subparsers(
        dest="command",  # Name of the argument that will store the subcommand chosen
        help="Available commands",
        required=True,  # Forces the user to select a subcommand
    )

    # --- Subparser for the 'greet' command ---
    greet_parser = subparsers.add_parser("greet", help="Greets a user by name.")
    greet_parser.add_argument("name", type=str, help="The name of the person to greet.")
    greet_parser.add_argument(
        "-l", "--loud", action="store_true", help="Shout the greeting in uppercase."
    )
    # Set the function to call when this subparser is chosen
    greet_parser.set_defaults(func=greet)

    # --- Subparser for the 'calculate' command ---
    calc_parser = subparsers.add_parser("calculate", help="Calculates the sum of numbers.")
    calc_parser.add_argument(
        "numbers",  # Positional argument: one or more numbers
        type=int,
        nargs="+",  # Requires one or more arguments
        help="A list of integers to sum.",
    )
    # Set the function to call when this subparser is chosen
    calc_parser.set_defaults(func=calculate)

    # 3. Parse the arguments
    args = parser.parse_args(argv)

    # 4. Execute the appropriate function based on the chosen subparser
    # The 'func' attribute was set by set_defaults in each subparser.
    try:
        # Call the function associated with the chosen sub-command, passing the parsed arguments.
        # The return value of the handler function will be the exit code.
        return args.func(args)
    except Exception as e:
        # Catch any exceptions raised by the subcommand handlers
        print(f"Error executing command '{args.command}': {e}")
        return 1  # Indicate an error


# --- Handler Functions for Subcommands ---


def greet(args: argparse.Namespace) -> int:
    """
    Handles the 'greet' subcommand logic.
    """
    name = args.name
    if args.loud:
        message = f"HELLO, {name.upper()}!"
    else:
        message = f"Hello, {name}."
    print(message)
    return 0  # Success


def calculate(args: argparse.Namespace) -> int:
    """
    Handles the 'calculate' subcommand logic.
    """
    total = sum(args.numbers)
    print(f"The sum of {args.numbers} is: {total}")
    return 0  # Success
