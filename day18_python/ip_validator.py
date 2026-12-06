# ip_validator.py
# A command-line tool that reads a file of IP addresses (one per line),
# validates each one using the ipaddress module, and reports valid vs invalid entries.

import argparse
import ipaddress
import sys


def validate_ips(filename):
    """Read IP addresses from a file and return (valid, invalid) lists of lines."""
    valid = []
    invalid = []

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            try:
                ipaddress.ip_address(line)
                valid.append(line)
            except ValueError:
                invalid.append(line)

    return valid, invalid


def main():
    parser = argparse.ArgumentParser(
        description="Validate a list of IP addresses from a file."
    )
    parser.add_argument(
        "--file", required=True, help="Path to a text file containing one IP address per line"
    )
    args = parser.parse_args()

    try:
        valid, invalid = validate_ips(args.file)
    except FileNotFoundError:
        print(f"Error: File '{args.file}' was not found.")
        sys.exit(1)

    print(f"Checked file: {args.file}")
    print(f"Valid IPs ({len(valid)}):")
    for ip in valid:
        print(f"  {ip}")

    print(f"Invalid IPs ({len(invalid)}):")
    for ip in invalid:
        print(f"  {ip}")


if __name__ == "__main__":
    main()
