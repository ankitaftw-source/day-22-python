students ={
    "Aarya": 96,
    "Aaryika": 90,
    "Bob": 85,
    "Cidel": 95,
    "Darsh": 70,
    "Eklavya": 80,
    "Lakshya": 40,
    "Manikya": 67,
    "Parv": 91
}
total=0
for score in students.values():
    total += score
average = total / len(students)
print("Class average", average)
highest_student = max(students, key=students.get)
lowest_student = min(students, key=students.get)
print("Highest scrorer", highest_student, "-", students[highest_student])
print("Lowest scrorer", lowest_student, "-", students[lowest_student])
name = input("Enter student name:")
grade = students.get(name)
if grade is not None:
    print(name, "Scored", grade, "marks")
else:
    print("Student's name not found!")