# Q18: Calculate the volume of a cube and a cuboid.

try:
    side = float(input("Enter side of the cube: "))
    length = float(input("Enter length of the cuboid: "))
    breadth = float(input("Enter breadth of the cuboid: "))
    height = float(input("Enter height of the cuboid: "))

    if side <= 0 or length <= 0 or breadth <= 0 or height <= 0:
        print("All dimensions must be positive numbers.")
    else:
        cube_volume = side ** 3
        cuboid_volume = length * breadth * height
        print(f"Volume of cube: {cube_volume:.2f}")
        print(f"Volume of cuboid: {cuboid_volume:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

