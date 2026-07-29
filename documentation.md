Student Roster SQLite CRUD
Overview

A simple Python program that manages a student roster using SQLite.

The project demonstrates CRUD operations:

Create → Add students
Read → Retrieve student records
Update → Modify student information
Delete → Remove students

The database is stored in:

school.db
Database Structure

The program creates a students table:

Column Type Description
id INTEGER PRIMARY KEY AUTOINCREMENT Unique student ID
name TEXT NOT NULL Student name
grade INTEGER NOT NULL Grade level (9-12)
gpa REAL GPA (0.0-4.0)
CRUD Functions
Create
add_student(conn, name, grade, gpa)

Adds a new student to the database.

Before inserting data, the function validates:

Name is not empty
Grade is between 9-12
GPA is between 0.0-4.0

The function:

Validates input
Creates a database cursor
Executes an INSERT statement
Commits the transaction
Returns the new student's ID
Read
get_all_students(conn)

Returns all students stored in the database.

Uses:

SELECT \* FROM students

fetchall() retrieves all rows and returns them as a list.

get_student_by_id(conn, student_id)

Retrieves one student using their unique ID.

Example:

get_student_by_id(conn, 1)

The comma in:

(student_id,)

creates a one-item tuple required by SQLite parameter substitution.

Returns:

Student record if found
None if no matching ID exists
Update
update_student_gpa(conn, student_id, new_gpa)

Updates one student's GPA.

Uses:

UPDATE students
SET gpa = ?
WHERE id = ?

WHERE id = ? ensures only the selected student is updated.

The function:

Validates the new GPA
Commits successful changes
Rolls back if a database error occurs
Returns True if updated, False if no student exists
Delete
delete_student(conn, student_id)

Removes a student using their ID.

Uses:

DELETE FROM students
WHERE id = ?

The WHERE clause prevents deleting all records accidentally.

The function:

Commits successful deletions
Rolls back database errors
Returns True if deleted, False if no student exists
Key Concepts Practiced

This project demonstrates:

Python functions
SQLite database connections
SQL CRUD operations
Parameterized SQL queries
Input validation
Transactions (commit and rollback)
Working with database results
Design Decisions
Student IDs

Students are identified by:

id

rather than names because names are not unique.

Example:

ID 1 - Bob
ID 2 - Bob

Both students can exist.

Parameterized SQL

All SQL statements use:

?

placeholders.

Example:

VALUES (?, ?, ?)

This safely passes values to SQLite and helps prevent SQL injection.

Future Improvements

The project is intentionally simple and focused on learning CRUD fundamentals.

As the application grows, possible improvements include:

Separating database code from application logic
Adding automated tests
Adding logging
Creating a user interface or API
Improving database configuration management

The goal is to build a clear working solution first, then improve the design as requirements grow.
