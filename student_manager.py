students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = float(input("Enter marks: "))

    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if not students:
        print("No student records found.\n")
        return

    print("\n--- Student Records ---")
    for s in students:
        print(f"Name: {s['name']} | Roll: {s['roll']} | Marks: {s['marks']}")
    print()


def search_student():
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found:")
            print(f"Name: {s['name']}")
            print(f"Marks: {s['marks']}\n")
            return

    print("Student not found.\n")


def calculate_average():
    if not students:
        print("No students available.\n")
        return

    total = sum(s["marks"] for s in students)
    average = total / len(students)

    print(f"Average Marks: {average:.2f}\n")


def display_topper():
    if not students:
        print("No students available.\n")
        return

    topper = max(students, key=lambda x: x["marks"])

    print("\nTopper Details:")
    print(f"Name: {topper['name']}")
    print(f"Roll: {topper['roll']}")
    print(f"Marks: {topper['marks']}\n")


def menu():
    while True:
        print("===== Student Record Manager =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Calculate Average Marks")
        print("5. Display Topper")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            calculate_average()
        elif choice == "5":
            display_topper()
        elif choice == "6":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice!\n")


menu()