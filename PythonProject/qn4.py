
while True:
    print("\n--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 3:
        print("Exiting program. Thank you!")
        break

    match choice:
        case 1:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result =", num1 + num2)

        case 2:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result =", num1 - num2)

        case _:
            print("Invalid choice! Please select 1, 2, or 3.")