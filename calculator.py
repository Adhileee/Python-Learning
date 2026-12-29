"""Basic calculator operations."""


def run_calculator():
    print("\n--- SMART CALCULATOR ---")
    try:
        first = float(input("First number: "))
        operator = input("Operator (+, -, *, /, %, **): ").strip()
        second = float(input("Second number: "))

        if operator == "+":
            result = first + second
        elif operator == "-":
            result = first - second
        elif operator == "*":
            result = first * second
        elif operator == "/":
            if second == 0:
                print("Error: division by zero is not allowed.")
                return
            result = first / second
        elif operator == "%":
            if second == 0:
                print("Error: modulo by zero is not allowed.")
                return
            result = first % second
        elif operator == "**":
            result = first ** second
        else:
            print("Unsupported operator.")
            return

        print(f"Result: {result:g}")
    except ValueError:
        print("Please enter valid numbers.")
