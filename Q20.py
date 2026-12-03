# Q20: Calculate the quotient and remainder of two numbers.

try:
    dividend = int(input("Enter dividend (integer): "))
    divisor = int(input("Enter divisor (integer): "))

    if divisor == 0:
        print("Error: Division by zero is not allowed.")
    else:
        quotient = dividend // divisor
        remainder = dividend % divisor
        print("Quotient:", quotient)
        print("Remainder:", remainder)
except ValueError:
    print("Invalid input! Please enter valid integers.")

