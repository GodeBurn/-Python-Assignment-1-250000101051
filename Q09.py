# Q09: Swap two variables using a temporary variable.

try:
    first_num = int(input("Enter first number: "))
    second_num = int(input("Enter second number: "))

    print(f"Before swapping: first = {first_num}, second = {second_num}")

    temp = first_num
    first_num = second_num
    second_num = temp

    print(f"After swapping: first = {first_num}, second = {second_num}")
except ValueError:
    print("Invalid input! Please enter valid integers.")

