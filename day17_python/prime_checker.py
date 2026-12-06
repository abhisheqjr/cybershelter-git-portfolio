# prime_checker.py
# Checks whether a given number is a prime number.

def is_prime(n):
    """Return True if n is a prime number, False otherwise."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def main():
    test_values = [1, 0, -5, 2, 17, 18, 97, "abc"]
    for value in test_values:
        if isinstance(value, int):
            result = is_prime(value)
            print(f"{value} -> {'Prime' if result else 'Not Prime'}")
        else:
            print(f"{value} -> Invalid input (not an integer)")


if __name__ == "__main__":
    main()
