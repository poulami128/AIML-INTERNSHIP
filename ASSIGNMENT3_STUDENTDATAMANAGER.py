students = {}
for i in range(5):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks
topper_name = ""
topper_marks = 0
total = 0
print("\nStudent Grades:")
for name in students:
    marks = students[name]
    total += marks
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "F"
    print(name, "-", marks, "-", grade)
    if marks > topper_marks:
        topper_marks = marks
        topper_name = name
average = total / 5
print("\nTopper:", topper_name, "-", topper_marks)
print("Class Average:", average)