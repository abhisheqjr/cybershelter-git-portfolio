# file_io_demo.py
# Demonstrates writing to and reading from a text file using open() as a context manager.

def write_lines(filename, lines):
    """Write a list of lines to a file, one per line."""
    with open(filename, "w") as f:
        for line in lines:
            f.write(line + "\n")


def read_lines(filename):
    """Read all lines from a file and return them as a list, without trailing newlines."""
    with open(filename, "r") as f:
        return [line.strip() for line in f]


def main():
    sample_lines = ["192.168.1.1", "10.0.0.5", "not_an_ip"]
    write_lines("sample.txt", sample_lines)
    print("Wrote sample.txt")

    read_back = read_lines("sample.txt")
    print(f"Read back: {read_back}")


if __name__ == "__main__":
    main()
