# os_sys_demo.py
# Demonstrates sys.argv, os.path.exists, and os.listdir.

import os
import sys


def main():
    print(f"Script name: {sys.argv[0]}")
    print(f"Arguments passed: {sys.argv[1:]}")

    print(f"Does sample.txt exist? {os.path.exists('sample.txt')}")
    print(f"Does missing.txt exist? {os.path.exists('missing.txt')}")

    print(f"Files in current directory: {os.listdir('.')}")


if __name__ == "__main__":
    main()
