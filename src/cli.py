"""
Command-line interface for the password strength checker.
"""

import argparse
import sys
from password_checker import check_password


def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="Check password strength and get security recommendations."
    )
    parser.add_argument(
        "password", nargs="?", help="Password to check (leave blank for interactive mode)"
    )
    parser.add_argument(
        "-f",
        "--file",
        help="Check passwords from a file (one per line)",
        type=str,
    )

    args = parser.parse_args()

    if args.file:
        check_from_file(args.file)
    elif args.password:
        check_single_password(args.password)
    else:
        interactive_mode()


def check_single_password(password: str):
    """Check a single password and display results."""
    strength, feedback, score = check_password(password)

    print("\n" + "=" * 50)
    print(f"Strength: {strength} (Score: {score}/8)")
    print("=" * 50)

    if feedback:
        print("\nSuggestions to improve:")
        for suggestion in feedback:
            print(f"  • {suggestion}")
    else:
        print("\n✓ Great password! No suggestions.")

    print()


def interactive_mode():
    """Interactive mode for checking passwords."""
    print("=" * 50)
    print("Password Strength Checker")
    print("=" * 50)

    while True:
        try:
            password = input("\nEnter password (or 'quit' to exit): ").strip()

            if password.lower() == "quit":
                print("Goodbye!")
                break

            if not password:
                print("Please enter a password.")
                continue

            check_single_password(password)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


def check_from_file(filepath: str):
    """Check passwords from a file."""
    try:
        with open(filepath, "r") as f:
            passwords = [line.strip() for line in f if line.strip()]

        print(f"\nChecking {len(passwords)} password(s)...\n")

        for i, password in enumerate(passwords, 1):
            print(f"[{i}] Password: {'*' * len(password)}")
            strength, feedback, score = check_password(password)
            print(f"    Strength: {strength} (Score: {score}/8)")
            if feedback:
                for suggestion in feedback:
                    print(f"    • {suggestion}")
            print()

    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
