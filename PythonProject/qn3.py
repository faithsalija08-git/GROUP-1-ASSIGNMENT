import math

sqrt_age = 5

# Calculate age
age = math.pow(sqrt_age, 2)

# Display age using if statement
if age > 0:
    print("The actual age is:", int(age))

# Accept three marks
mark1 = float(input("Enter first mark: "))
mark2 = float(input("Enter second mark: "))
mark3 = float(input("Enter third mark: "))

# Assume first mark is highest and lowest
highest = mark1
lowest = mark1

# Compare second mark
if mark2 > highest:
    highest = mark2
if mark2 < lowest:
    lowest = mark2

# Compare third mark
if mark3 > highest:
    highest = mark3
if mark3 < lowest:
    lowest = mark3

# Display results
print("Highest mark:", highest)
print("Lowest mark:", lowest)