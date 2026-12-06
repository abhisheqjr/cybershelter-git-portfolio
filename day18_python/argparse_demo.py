# argparse_demo.py
# Demonstrates basic argparse usage with a required --name argument.

import argparse


def main():
    parser = argparse.ArgumentParser(description="Greet a person by name.")
    parser.add_argument("--name", required=True, help="The name of the person to greet")
    args = parser.parse_args()

    print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
