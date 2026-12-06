# csv_demo.py
# Demonstrates writing and reading a CSV file using the csv module.

import csv


def write_csv(filename):
    """Write a small CSV file of sample IP addresses with a label."""
    rows = [
        ["ip", "label"],
        ["192.168.1.1", "router"],
        ["10.0.0.5", "server"],
        ["999.999.999.999", "invalid"],
    ]
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def read_csv(filename):
    """Read a CSV file and print each row as a dictionary using the header row as keys."""
    with open(filename, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(row)


def main():
    write_csv("ips.csv")
    print("Wrote ips.csv")
    read_csv("ips.csv")


if __name__ == "__main__":
    main()
