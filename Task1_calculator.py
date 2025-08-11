def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def main():
    print("Basic Calculator — choose an operation:")
    while True:
        print("\n1) Add\n2) Subtract\n3) Multiply\n4) Divide\n5) Exit")
        choice = input("Enter choice (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in {"1","2","3","4"}:
            print("Invalid choice. Choose 1-5.")
            continue

        x = get_number("Enter first number: ")
        y = get_number("Enter second number: ")

        if choice == "1":
            result = add(x, y)
            op = "+"
        elif choice == "2":
            result = subtract(x, y)
            op = "-"
        elif choice == "3":
            result = multiply(x, y)
            op = "*"
        else:  # choice == "4"
            result = divide(x, y)
            op = "/"
            if result is None:
                print("Error: Division by zero is not allowed.")
                continue

        print(f"{x} {op} {y} = {result}")

if __name__ == "__main__":
    main()
