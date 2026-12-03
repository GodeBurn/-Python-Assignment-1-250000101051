# Q19: Calculate the square and cube of a given number.

try:
    number = float(input("Enter a number: "))

    square = number ** 2
    cube = number ** 3
    print(f"Square of {number}: {square}")
    print(f"Cube of {number}: {cube}")
except ValueError:
    print("Invalid input! Please enter a numeric value.")

