# Q05: Demonstrate the use of valid and invalid Python identifiers.

import keyword

student_name = "Aarav"
_roll_no = 101
marks1 = 88
TotalScore = 95

print("Valid identifier values:", student_name, _roll_no, marks1, TotalScore)


candidates = ["student_name", "_roll_no", "123name", "my-var", "total marks", "class"]
for item in candidates:
    is_valid = item.isidentifier() and not keyword.iskeyword(item)
    print(f"'{item}' -> Valid identifier? {is_valid}")

