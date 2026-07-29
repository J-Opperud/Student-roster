import sqlite3


def create_connection():
    conn = sqlite3.connect("school.db")
    conn.row_factory = sqlite3.Row

    conn.execute("""CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    grade INTEGER NOT NULL,
    gpa REAL)
    """)
    conn.commit()
    return conn


def add_student(conn: sqlite3.Connection, name: str, grade: int, gpa: float)-> int:
    """Add a student to the database and return the new student's ID."""

    if not name.strip():
        raise ValueError("Name cannot be empty.")

    if grade < 9 or grade > 12:
        raise ValueError("Grade must be between 9 and 12.")

    if gpa < 0.0 or gpa >4.0:
        raise ValueError("GPA must be between 0.0 and 4.0." )
    cursor = conn. cursor()

    cursor.execute(
        """
        INSERT INTO students (name, grade, gpa)
        VALUES (?, ?, ?)
        """,
        (name, grade, gpa)
        )
    conn.commit()
    return cursor.lastrowid

def get_all_students(conn: sqlite3.Connection)-> list:
    """Returns all students in the database."""

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    return students

def get_student_by_id(conn: sqlite3.Connection, student_id: int):
    """retrieves a student by their unique assigned ID"""

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * 
        FROM students
        WHERE id = ?
        """,
        (student_id,)
        )

    student = cursor.fetchone()
    return student

def update_student_gpa(conn: sqlite3.Connection, student_id: int, new_gpa: float)-> bool:
    """Updating a students G.P.A"""
    if new_gpa < 0.0 or new_gpa >4.0:
        raise ValueError("GPA must be between 0.0 and 4.0." )

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE students
            SET gpa = ?
            WHERE id = ?
            """,
            (new_gpa, student_id)
            )

        conn.commit()

        return cursor.rowcount >0

    except sqlite3.Error:
        conn.rollback()
        raise

def delete_student(conn: sqlite3.Connection, student_id: int)-> bool:
    """Delete a student by ID
    Returns:
        True if a student was deleted.
        False if no student with that ID exists."""
    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM students
            WHERE id = ?
            """,
            (student_id,)
            )

        conn.commit()

        return cursor.rowcount > 0
    except sqlite3.Error:
        conn.rollback()
        raise









    

if __name__ == "__main__":
    conn = create_connection()

    print("connected to school.db!")
    add_student(conn,"Larry",10,3.2)
    add_student(conn,"Moe", 11, 3.6)
    add_student(conn,"Curly", 9, 2.9)
    add_student(conn,"Shemp",12 ,3.4)
    add_student(conn,"Goober", 10, 3.1)
    students = get_all_students(conn)
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(dict(student))

    print("\n get_student_by_id...")

    student = get_student_by_id(conn, 1)

    if student:
        print(dict(student))
    else:
        print("Student not found.")

    print("\n missing student...")

    student = get_student_by_id(conn, 999)

    if student:
        print(dict(student))
    else:
        print("Student not found.")

    print("\n update_student_gpa...")

    updated = update_student_gpa(conn, 1, 4.0)

    if updated:
        print("GPA updated successfully.")
    else:
        print("Student not found.")

    student = get_student_by_id(conn, 1)
    print(dict(student))


    print("\n update with missing student...")

    updated = update_student_gpa(conn, 999, 3.5)

    if updated:
        print("GPA updated successfully.")
    else:
        print("Student not found.")
    print("\n delete_student...")

    deleted = delete_student(conn, 2)

    if deleted:
        print("Student deleted successfully.")
    else:
        print("Student not found.")

    print("\nRoster after deletion:")

    students = get_all_students(conn)

    for student in students:
        print(dict(student))


    print("\nTesting delete with missing student...")

    deleted = delete_student(conn, 999)

    if deleted:
        print("Student deleted successfully.")
    else:
        print("Student not found.")       

  
    conn.close()

