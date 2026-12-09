# Student Registration System

## Project Description
The Student Registration System is a simple Python-based application used to manage student information. It allows users to register new students, view student records, search for students, update student details, and delete student records.

The project uses Python and SQLite database to store student information permanently.

## Features
- Register new students
- View all registered students
- Search students using Student ID
- Update student information
- Delete student records
- Store student data in an SQLite database
- Simple menu-driven interface

## Technologies Used
- **Programming Language:** Python
- **Database:** SQLite3
- **IDE:** VS Code / Python IDLE

## Requirements
- Python 3.x
- SQLite3 (included with Python)

No external Python libraries are required.

## Project Structure

```text
Student-Registration-System/
│
├── student_registration.py
├── student_registration.db
└── README.md
```

## How to Run the Project

1. Install Python 3.x on your computer.
2. Download or clone this project.
3. Open the project folder in VS Code or Python IDLE.
4. Open the terminal.
5. Run the following command:

```bash
python student_registration.py
```

6. The Student Registration System menu will appear.
7. Select an option to perform the required operation.

## Main Menu

```text
========================================
     STUDENT REGISTRATION SYSTEM
========================================
1. Register Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
========================================
```

## Database Information

The project uses SQLite3 to store student details.

### Student Table Fields

| Field Name | Description |
|---|---|
| ID | Unique Student ID |
| Name | Student Name |
| Age | Student Age |
| Gender | Student Gender |
| Course | Selected Course |
| Email | Student Email |
| Phone | Student Phone Number |

The database file is automatically created when the program runs for the first time.

## Advantages
- Easy to use.
- Simple and user-friendly interface.
- Automatically saves student records.
- Reduces manual record management.
- Supports basic CRUD operations.

## Future Enhancements
- Login and authentication system.
- Graphical user interface (GUI).
- Student fee management.
- Student attendance management.
- Generate student reports.

## Author
Student Registration System Project

## License
This project is created for educational and learning purposes.
