# Q15: Calculate the total and average of five subject marks.

try:
    total_marks = 0.0
    for subject_num in range(1, 6):
        mark = float(input(f"Enter marks for subject {subject_num}: "))
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")
        total_marks += mark

    average_marks = total_marks / 5
    print(f"Total Marks: {total_marks:.2f}")
    print(f"Average Marks: {average_marks:.2f}")
except ValueError as err:
    print(f"Invalid input! {err}")

