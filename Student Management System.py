student = [{"name": "Alice", "age": 20, "marks": "87", "roll_no": 1}, {"name": "Bob", "age": 22, "marks": "93", "roll_no": 2}, {"name": "Charlie", "age": 19, "marks": "64", "roll_no": 3}]
def add_student():
    print("Enter student's name, age, and marks,roll_no:")
    name = input("Name: ")
    age = input("Age: ")
    roll_no = len(student) + 1
    marks = input("Marks: ")
    while True:
        if not marks.isdigit():
            print("Invalid marks. Please enter a number.")
            marks = input("Marks: ")
        elif int(marks) < 0 or int(marks) > 100:
            print("Invalid marks")
            marks = input("Marks: ")
        else:
            marks = int(marks)
            break
        if not age.isdigit():
            print("Invalid age. Please enter a number.")
            age = input("Age: ")
        elif int(age) < 0 or int(age) > 100:
            print("Invalid age")
            age = input("Age: ")
        elif int(age) in range(0, 100):
            age = int(age)
            break
    student.append({"name": name, "age": age, "marks": marks, "roll_no": roll_no})
def remove_student():
    name = input("Enter the name of the student to remove: ")
    for s in student:
        if s["name"] == name:
            student.remove(s)
            print("Student removed.")
            break
    else:
        print("Student not found.")
def update_marks():
    name = input("Enter the name of the student to update marks: ")
    roll_no = input("Enter the roll number of the student: ")
    marks = input("Enter the new marks: ")
    while True:
        if not roll_no.isdigit():
            print("Invalid roll number. Please enter a number.")
            roll_no = input("Enter the roll number of the student: ")
        else:
            roll_no = int(roll_no)
            break
    while True:
        if not marks.isdigit():
            print("Invalid marks. Please enter a number.")
            marks = input("Enter the new marks: ")
        elif int(marks) < 0 or int(marks) > 100:
            print("Invalid marks")
            marks = input("Enter the new marks: ")
        else:
            break
    for s in student:
            if s["roll_no"] == roll_no and s["name"].lower() == name.lower():
                s["marks"] = marks
                print("Marks updated.")
                break
    else:
        print("Student not found.")

def all_students():
    for s in student:
        print(s["name"], s["age"], s["marks"])

def rank_students():
    ranked_students = sorted(student, key=lambda s: s["marks"], reverse=True)
    for s in ranked_students:
        print(s["name"], s["age"], s["marks"], s["roll_no"])

while True:
    print("Select an option:")
    print("1. Add a student")
    print("2. Remove a student")
    print("3. Search for a student")
    print("4. Update student marks")
    print("5. Display all students")
    print("6. Rank students by marks")
    print("7. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
        print("Updated student list:")
        for s in student:
            print(s["name"], s["age"], s["marks"], s["roll_no"])
    elif choice == "2":
        remove_student()
        print("Updated student list:")
        all_students()
    elif choice == "3":
        name = input("Enter the name of the student to search: ")
        for s in student:
            if s["name"].lower() == name.lower():
                print(s["name"], s["age"], s["marks"], s["roll_no"])
                break
        else:
            print("Student not found.")
    elif choice == "4":
        update_marks()
    elif choice == "5":
        print("All students:")
        for s in student:
            print(s["name"], s["age"], s["marks"], s["roll_no"])
    elif choice == "6":
        rank_students()
    elif choice == "7":
        break
    else:
        print("Invalid choice. Please try again.")
    