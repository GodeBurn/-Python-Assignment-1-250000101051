# Q45: Accept the length and breadth of a rectangle and display its area.

try:
    length = float(input("Enter length of rectangle: "))
    breadth = float(input("Enter breadth of rectangle: "))

    if length <= 0 or breadth <= 0:
        print("Length and breadth must be positive numbers.")
    else:
        area = length * breadth
        print(f"Area of the rectangle: {area:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

