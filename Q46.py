# Q46: Accept five subject marks from the user and display their total.

try:
    total = 0.0
    for i in range(1, 6):
        mark = float(input(f"Enter marks for subject {i}: "))
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")
        total += mark

    print(f"Total marks of five subjects: {total:.2f}")
except ValueError as err:
    print(f"Invalid input! {err}")

