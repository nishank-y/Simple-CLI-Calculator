def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b
def modulus(a, b):
    if b == 0:
        return "Error: Cannot perform modulus with zero."
    return a % b
def show_menu():
    print("\n----- Simple CLI Calculator -----")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Modulus (%)")
    print("6. Exit")
def main():
    last_result = None
    while True:
        show_menu()
        choice = input("Choose an operation (1-6): ")
        if choice == '6':
            print("Exited Calculator")
            break
        if choice not in ['1', '2', '3', '4', '5']:
            print("Invalid choice. Please try again.")
            continue
        if last_result is not None:
            print("\n Number Input Options:")
            print("1. Enter new numbers")
            print("2. Use last result as first number")
            input_mode = input("Choose an option (1 or 2): ")
        else:
            input_mode = '1'
        if input_mode == '2':
            num1 = last_result
            try:
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue
        else:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
                continue
        if choice == '1':
            result = add(num1, num2)
        elif choice == '2':
            result = subtract(num1, num2)
        elif choice == '3':
            result = multiply(num1, num2)
        elif choice == '4':
            result = divide(num1, num2)
        elif choice == '5':
            result = modulus(num1, num2)
        print(f"Result: {result}")
        last_result = result
if __name__ == "__main__":
    main()
