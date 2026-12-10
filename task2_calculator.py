"""CodSoft Task 2: Basic command-line calculator."""

def calculate(first, operator, second):
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    if operator == "%":
        if second == 0:
            raise ZeroDivisionError("Cannot calculate remainder with zero.")
        return first % second
    raise ValueError("Unsupported operation.")

def main():
    print("===== PYTHON CALCULATOR =====")
    print("Operations: +  -  *  /  %")
    while True:
        try:
            first = float(input("\nEnter the first number: "))
            operator = input("Choose an operation (+, -, *, /, %): ").strip()
            second = float(input("Enter the second number: "))
            result = calculate(first, operator, second)
            print(f"Result: {first:g} {operator} {second:g} = {result:g}")
        except ValueError as error:
            print(f"Input error: {error}")
        except ZeroDivisionError as error:
            print(error)

        again = input("Another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the calculator!")
            break

if __name__ == "__main__":
    main()
