# Student Management System (CRUD)

## 📌 Project Overview

This is a simple **Student Management System** built using **Python and MySQL**.
It performs CRUD operations (**Create, Read, Update, Delete**) using a menu-driven command-line interface.

---

## 🚀 Features

* Add new student records
* View all student records
* Update student details

  * Name
  * Age
  * Course
  * Email
* Delete student records
* Reset table and restart IDs
* Exit system safely

---

## 🛠️ Technologies Used

* Python
* MySQL
* mysql-connector-python

---

## 🗄️ Database Details

**Database Name:** `student_management`

**Table Name:** `students`

### Table Structure

| Column | Type                             |
| ------ | -------------------------------- |
| id     | INT, AUTO_INCREMENT, PRIMARY KEY |
| name   | VARCHAR(100)                     |
| age    | INT                              |
| course | VARCHAR(100)                     |
| email  | VARCHAR(100)                     |

---

## ⚙️ Setup Instructions

### 1. Install MySQL Connector

```bash
pip install mysql-connector-python
```

### 2. Create Database

```sql
CREATE DATABASE student_management;

USE student_management;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100),
    email VARCHAR(100)
);
```

### 3. Configure Database Connection

Update `database.py` with your MySQL credentials.

### 4. Run the Application

```bash
python main.py
```

---

## 📂 Project Structure

```text
StudentManagementSystem/
│
├── main.py
├── database.py
└── README.md
```

---

## 🎯 CRUD Operations

### Create

Add a new student record.

### Read

View all student records.

### Update

Modify:

* Name
* Age
* Course
* Email

### Delete

Remove a student using Student ID.

### Reset Table

Delete all records and reset ID numbering using:

```sql
TRUNCATE TABLE students;
```

---

## 👨‍💻 Output Example

```text
===== Student Management System =====

1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Exit
6. Reset Table
```

---

## 🏁 Result

A fully working Python + MySQL CRUD application that demonstrates database connectivity, SQL operations, and menu-driven application development.

---

## 👨‍💻 Author

Keerthi Jelsin

Python & MySQL CRUD Project



INSERT INTO students(name, age, course, email)
VALUES ('John', 20, 'BCA', 'john@gmail.com');



DELETE FROM students
WHERE name = 'John';



UPDATE students
SET name = 'John',
    age = 21,
    course = 'BCA',
    email = 'johnnew@gmail.com'
WHERE id = 1;