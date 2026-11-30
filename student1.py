
name = input("Enter student name: ")
program = input("Enter program: ")
semester = input("Enter semester: ")

n = int(input("Enter number of courses: "))

courses = []

for i in range(n):
    course = input("Enter course name: ")
    marks = int(input("Enter marks: "))
    courses.append((course, marks))

print("\n--- STUDENT DETAILS ---")
print("Name:", name)
print("Program:", program)
print("Semester:", semester)

print("\n--- COURSE DETAILS ---")

for course, marks in courses:
    print(course, ":", marks)

