# safe_divider.py
# Takes a number from the user and divides 100 by it, with proper exception handling.

def safe_divide(user_input):
    """Attempt to divide 100 by the user's input, handling bad input and zero."""
    try:
        number = float(user_input)
        result = 100 / number
        print(f"100 / {user_input} = {result}")
    except ValueError:
        print(f"Error: '{user_input}' is not a valid number.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    finally:
        print("Attempt finished.\n")


def main():
    user_input = input("Enter a number to divide 100 by: ")
    safe_divide(user_input)


if __name__ == "__main__":
    main()
