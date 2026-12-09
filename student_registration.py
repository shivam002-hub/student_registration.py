
import sqlite3

# Connect to database
conn = sqlite3.connect("student_registration.db")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL
)
""")
conn.commit()


# Register Student
def register_student():
    print("\n--- STUDENT REGISTRATION ---")

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    course = input("Enter Course: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone Number: ")

    cursor.execute("""
    INSERT INTO students (name, age, gender, course, email, phone)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, gender, course, email, phone))

    conn.commit()
    print("\nStudent Registered Successfully!")
    print("Student ID:", cursor.lastrowid)


# View All Students
def view_students():
    print("\n--- REGISTERED STUDENTS ---")

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if not records:
        print("No student records found.")
        return

    for student in records:
        print("\nStudent ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Gender:", student[3])
        print("Course:", student[4])
        print("Email:", student[5])
        print("Phone:", student[6])
        print("-" * 35)


# Search Student
def search_student():
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Gender:", student[3])
        print("Course:", student[4])
        print("Email:", student[5])
        print("Phone:", student[6])
    else:
        print("Student Not Found!")


# Update Student
def update_student():
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student Not Found!")
        return

    print("Leave blank to keep the existing value.")

    name = input(f"Enter New Name [{student[1]}]: ") or student[1]
    age_input = input(f"Enter New Age [{student[2]}]: ")
    age = int(age_input) if age_input else student[2]
    gender = input(f"Enter New Gender [{student[3]}]: ") or student[3]
    course = input(f"Enter New Course [{student[4]}]: ") or student[4]
    email = input(f"Enter New Email [{student[5]}]: ") or student[5]
    phone = input(f"Enter New Phone [{student[6]}]: ") or student[6]

    cursor.execute("""
    UPDATE students
    SET name=?, age=?, gender=?, course=?, email=?, phone=?
    WHERE id=?
    """, (name, age, gender, course, email, phone, student_id))

    conn.commit()
    print("Student Details Updated Successfully!")


# Delete Student
def delete_student():
    print("\n--- DELETE STUDENT ---")

    student_id = input("Enter Student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        confirm = input(
            f"Are you sure you want to delete {student[1]}? (yes/no): "
        )

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE id = ?",
                (student_id,)
            )
            conn.commit()
            print("Student Deleted Successfully!")
        else:
            print("Delete Cancelled.")
    else:
        print("Student Not Found!")


# Main Menu
def main():
    while True:
        print("\n")
        print("=" * 40)
        print("     STUDENT REGISTRATION SYSTEM")
        print("=" * 40)
        print("1. Register Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("=" * 40)

        choice = input("Enter Your Choice (1-6): ")

        try:
            if choice == "1":
                register_student()

            elif choice == "2":
                view_students()

            elif choice == "3":
                search_student()

            elif choice == "4":
                update_student()

            elif choice == "5":
                delete_student()

            elif choice == "6":
                print("\nThank You for Using Student Registration System!")
                break

            else:
                print("Invalid Choice! Please Try Again.")

        except ValueError:
            print("Invalid input! Please enter a valid age or ID.")

        except sqlite3.Error as error:
            print("Database Error:", error)


# Run Program
if __name__ == "__main__":
    try:
        main()
    finally:
        conn.close()
