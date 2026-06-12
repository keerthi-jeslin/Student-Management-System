from database import get_connection

conn = get_connection()
cursor = conn.cursor()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")
    print("6. Reset Table")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        email = input("Enter Email: ")

        query = """
        INSERT INTO students(name, age, course, email)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (name, age, course, email))
        conn.commit()

        print("Student Added Successfully!")

    elif choice == "2":
        cursor.execute("SELECT * FROM students")

        students = cursor.fetchall()

        if len(students) == 0:
            print("No Records Found!")
        else:
            print("\nStudent Records:")
            for student in students:
                print(student)

    elif choice == "3":
        student_id = int(input("Enter Student ID to Update: "))

        print("\nUpdate Options")
        print("1. Name")
        print("2. Age")
        print("3. Course")
        print("4. Email")

        update_choice = input("Enter your choice: ")

        if update_choice == "1":
            new_name = input("Enter New Name: ")

            cursor.execute(
                "UPDATE students SET name=%s WHERE id=%s",
                (new_name, student_id)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("Name Updated Successfully!")
            else:
                print("Student ID Not Found!")

        elif update_choice == "2":
            new_age = int(input("Enter New Age: "))

            cursor.execute(
                "UPDATE students SET age=%s WHERE id=%s",
                (new_age, student_id)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("Age Updated Successfully!")
            else:
                print("Student ID Not Found!")

        elif update_choice == "3":
            new_course = input("Enter New Course: ")

            cursor.execute(
                "UPDATE students SET course=%s WHERE id=%s",
                (new_course, student_id)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("Course Updated Successfully!")
            else:
                print("Student ID Not Found!")

        elif update_choice == "4":
            new_email = input("Enter New Email: ")

            cursor.execute(
                "UPDATE students SET email=%s WHERE id=%s",
                (new_email, student_id)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("Email Updated Successfully!")
            else:
                print("Student ID Not Found!")

        else:
            print("Invalid Update Option!")

    elif choice == "4":
        student_id = int(input("Enter Student ID to Delete: "))

        cursor.execute(
            "DELETE FROM students WHERE id=%s",
            (student_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Student Deleted Successfully!")
        else:
            print("Student ID Not Found!")

    elif choice == "5":
        print("Exiting Program...")
        cursor.close()
        conn.close()
        break

    elif choice == "6":
        confirm = input(
            "This will delete ALL students and reset IDs. Continue? (yes/no): "
        )

        if confirm.lower() == "yes":
            cursor.execute("TRUNCATE TABLE students")
            conn.commit()
            print("Table Reset Successfully! IDs will start from 1.")
        else:
            print("Operation Cancelled.")

    else:
        print("Invalid Choice! Please Try Again.")