def unit_converter():
    while True:
        # Display menu
        print("Unit Converter Menu:")
        print("1. Convert cm to m")
        print("2. Convert m to cm")
        print("3. Quit")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                # Convert cm to m
                cm = float(input("Enter value in centimeters: "))
                meters = cm / 100
                print(f"{cm} cm = {meters} m\n")

            case "2":
                # Convert m to cm
                m = float(input("Enter value in meters: "))
                centimeters = m * 100
                print(f"{m} m = {centimeters} cm\n")

            case "3":
                # Quit program
                print("Exiting program. Goodbye!")
                break

            case _:
                # Handle invalid choice
                print("Invalid choice! Please enter 1, 2, or 3.\n")


# Run the converter
unit_converter()