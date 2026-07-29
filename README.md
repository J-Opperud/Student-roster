Student Roster CRUD

A simple Python program that manages a student roster using SQLite.

## This project demonstrates the basic CRUD operations:

Create - Add new students
Read - View all students and find students by ID
Update - Change a student's GPA
Delete - Remove a student from the roster
Features
Creates a SQLite database (school.db)
Creates a students table automatically
Adds students with:
Name
Grade
GPA
Retrieves student records
Updates student GPA values
Deletes students
Includes basic input validation

## Requirements

Python 3.x
SQLite3 (included with Python)
Running the Program
Clone or download the project.
Open a terminal in the project folder.

## Run:

python student_roster.py

## The program will:

Connect to the database.
Create the student table if it does not exist.
Add sample students.
Display the roster.
Test finding students.
Update a student's GPA.
Delete a student.
Display the updated roster.
Database Structure

## The program creates a table called students.

Column Type Description
id INTEGER Primary key, automatically generated
name TEXT Student name
grade INTEGER Student grade level
gpa REAL Student GPA
Concepts Practiced

## This project focuses on:

Python functions
SQLite databases
SQL CRUD operations
Parameterized SQL queries
Database connections
Input validation
Working with returned database records

## Engineering Growth

This project is intentionally kept simple to focus on the core concepts of CRUD operations and database interaction.

As a project grows, it could be improved with additional engineering practices such as:

Separating database logic from application logic
Adding automated tests
Using configuration files for database settings
Improving error logging
Adding a user interface or API layer
Handling larger datasets more efficiently

The goal is to first build a clear, working solution and then improve the design as new requirements appear.
