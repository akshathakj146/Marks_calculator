marks = {
    "Kannada": 57,
    "Maths": 41,
    "Physics": 40,
    "C++": 47,
    "EVS": 38
}
total = 0
for subject, mark in marks.items():
    print(subject, "-", mark, "-", "Pass" if mark >= 40 else "Fail")
    total = total + mark
print("Total:", total)
print("Average:", total / 5)

