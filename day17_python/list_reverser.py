# list_reverser.py
# Reverses a list manually, without using the built-in reverse() or slicing.

def reverse_list(items):
    """Return a new list with items in reverse order, without using reverse() or slicing."""
    reversed_items = []
    for i in range(len(items) - 1, -1, -1):
        reversed_items.append(items[i])
    return reversed_items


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
