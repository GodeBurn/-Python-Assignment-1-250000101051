# Q17: Convert distance from kilometres to metres and centimetres.

try:
    kilometres = float(input("Enter distance in kilometres: "))

    if kilometres < 0:
        print("Distance cannot be negative.")
    else:
        metres = kilometres * 1000
        centimetres = kilometres * 100000
        print(f"Metres: {metres:.2f} m")
        print(f"Centimetres: {centimetres:.2f} cm")
except ValueError:
    print("Invalid input! Please enter a numeric value.")

