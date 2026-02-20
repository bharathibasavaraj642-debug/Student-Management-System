students = []

def add_student():
    name = input("Enter name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    students.append([name, roll, marks])
    print("Student added successfully!\n")

def view_students():
    print("\nStudent List:")
    for s in students:
        print("Name:", s[0], "Roll:", s[1], "Marks:", s[2])
    print()

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid choice\n")