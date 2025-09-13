# 1. Subjects stored in a tuple (cannot be changed)
subjects = ("Math", "Science", "English")

# 2. Students stored in a set (only unique names)
students = {"Alice", "Bob"}

# 3. Dictionary to store grades
grades = {
    "Alice": {"Math": [90, 85], "Science": [78], "English": [92]},
    "Bob": {"Math": [70], "Science": [88], "English": [75]}
}

# Function to add a new student
def add_student(name):
    if name in students:
        print(f"{name} already exists!")
    else:
        students.add(name)
        grades[name] = {subject: [] for subject in subjects}
        print(f"{name} added successfully.")

# Function to add a grade
def add_grade(name, subject, mark):
    if name in grades and subject in grades[name]:
        grades[name][subject].append(mark)
        print(f"Added {mark} to {name}'s {subject}.")
    else:
        print("Student or subject not found.")

# Function to show average grade of a student
def show_average(name):
    if name not in grades:
        print("Student not found.")
        return
    total, count = 0, 0
    for subject, marks in grades[name].items():
        total += sum(marks)
        count += len(marks)
    if count > 0:
        print(f"{name}'s average grade is {total / count:.2f}")
    else:
        print(f"{name} has no grades yet.")

# TESTING THE PROGRAM
print("\n--- Current Students ---")
print(students)

add_student("Charlie")
add_grade("Charlie", "Math", 95)
add_grade("Charlie", "Science", 88)

print("\n--- All Grades ---")
print(grades)

print("\n--- Averages ---")
show_average("Alice")
show_average("Charlie")
