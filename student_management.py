import csv
import os

FILE_NAME = "students.csv"


# ==============================
# Initialize File with Header
# ==============================
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Grade"])


# ==============================
# Check Student Exists
# ==============================
def student_exists(student_id):
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if not row:
                continue

            if row[0] == student_id:
                return True

    return False


# ==============================
# Add Student
# ==============================
def add_student():
    print("\nEnter Student Details")
    print("-----------------------")

    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    grade = input("Enter Grade: ").strip()

    # Validation
    if not student_id or not name:
        print("ID and Name cannot be empty.")
        return

    if not age.isdigit():
        print("Age must be a number.")
        return

    if "," in name or "," in grade:
        print("Comma not allowed in Name or Grade.")
        return

    if student_exists(student_id):
        print("Student ID already exists.")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, grade])

    print("Student added successfully.")


# ==============================
# View Students
# ==============================
def view_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        rows = list(reader)

    if len(rows) <= 1:
        print("No student records found.")
        return

    print("\n{:<10} {:<20} {:<10} {:<10}".format(
        "ID", "Name", "Age", "Grade"))
    print("-" * 50)

    # Skip header row
    for row in rows[1:]:

        if len(row) != 4:
            continue

        print("{:<10} {:<20} {:<10} {:<10}".format(
            row[0],
            row[1],
            row[2],
            row[3]
        ))


# ==============================
# Search Student
# ==============================
def search_student():
    student_id = input("Enter Student ID to search: ").strip()

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if not row or row[0] == "ID":
                continue

            if row[0] == student_id:
                print("\nStudent Found:")
                print("ID:", row[0])
                print("Name:", row[1])
                print("Age:", row[2])
                print("Grade:", row[3])
                return

    print("Student not found.")


# ==============================
# Update Student
# ==============================
def update_student():
    student_id = input("Enter Student ID to update: ").strip()
    updated = False

    with open(FILE_NAME, "r") as file:
        reader = list(csv.reader(file))

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)

        for row in reader:

            if not row:
                continue

            if row[0] == student_id:
                print("Enter new details:")
                name = input("New Name: ").strip()
                age = input("New Age: ").strip()
                grade = input("New Grade: ").strip()

                writer.writerow([student_id, name, age, grade])
                updated = True

            else:
                writer.writerow(row)

    if updated:
        print("Student updated successfully.")
    else:
        print("Student not found.")


# ==============================
# Delete Student
# ==============================
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()

    deleted = False

    with open(FILE_NAME, "r") as file:
        reader = list(csv.reader(file))

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)

        for row in reader:

            if not row:
                continue

            if row[0] == student_id:
                deleted = True
                continue

            writer.writerow(row)

    if deleted:
        print("Student deleted successfully.")
    else:
        print("Student not found.")


# ==============================
# Main Menu
# ==============================
def main():
    initialize_file()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting system...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()