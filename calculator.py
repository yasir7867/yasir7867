"""Accept two numbers and perform addition, subtraction, multiplication and division."""


def read_number(label):
    """Keep asking until the user types something Python can read as a float."""
    while True:
        try:
            return float(input(f"Enter {label} number: "))
        except ValueError:
            print("That is not a valid number. Please try again.")


def main():
    a = read_number("first")
    b = read_number("second")

    print(f"\nAddition:       {a} + {b} = {a + b}")
    print(f"Subtraction:    {a} - {b} = {a - b}")
    print(f"Multiplication: {a} * {b} = {a * b}")

    if b == 0:
        print("Division:       undefined (cannot divide by zero)")
    else:
        print(f"Division:       {a} / {b} = {a / b}")


if __name__ == "__main__":
    main()
