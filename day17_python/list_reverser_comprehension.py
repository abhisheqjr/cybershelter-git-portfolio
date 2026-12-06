# list_reverser_comprehension.py
# Rewrite of list_reverser.py using a list comprehension instead of a for loop.

def reverse_list(items):
    """Return a new list with items in reverse order, using a list comprehension."""
    return [items[i] for i in range(len(items) - 1, -1, -1)]


def main():
    test_cases = [
        [1, 2, 3, 4, 5],
        [],
        [42],
        ["a", "b", "c"],
    ]
    for case in test_cases:
        print(f"Original: {case} -> Reversed: {reverse_list(case)}")


if __name__ == "__main__":
    main()
