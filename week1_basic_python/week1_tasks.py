"""
Week 1: Basic Python Programs
"""

# Temperature Converter: Celsius to Fahrenheit and vice versa
def temp_converter():
    choice = input("Convert to (F)ahrenheit or (C)elsius? ").strip().lower()
    if choice == 'f':
        c = float(input("Enter temperature in Celsius: "))
        f = (c * 9/5) + 32
        print(f"{c}C = {f}F")
    elif choice == 'c':
        f = float(input("Enter temperature in Fahrenheit: "))
        c = (f - 32) * 5/9
        print(f"{f}F = {c}C")
    else:
        print("Invalid choice.")

# Calculator
def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operator (+, -, *, /): ").strip()
    if op == '+':
        print(a + b)
    elif op == '-':
        print(a - b)
    elif op == '*':
        print(a * b)
    elif op == '/':
        print(a / b if b != 0 else "Error: Division by zero")
    else:
        print("Invalid operator.")

# Average Temperature
def average_temperature():
    temps = list(map(float, input("Enter temperatures separated by space: ").split()))
    avg = sum(temps) / len(temps)
    print(f"Average temperature: {avg:.2f}")

if __name__ == "__main__":
    print("Week 1 Examples:")
    # temp_converter()
    # calculator()
    # average_temperature()
