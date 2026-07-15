# ==============================
# Import Database Connection
# ==============================
from database import connection, cursor

# ==============================
# Import Validation Functions
# ==============================
from validation import (
    validate_student_id,
    validate_name,
    validate_age,
    validate_gender,
    validate_course,
    validate_year,
    validate_semester,
    validate_marks,
    validate_cgpa,
    validate_email,
    validate_phone,
    validate_address,
)


# ==========================================
# Function to Add a New Student
# ==========================================
def add_student():

    # Get Student Name
    name = input("Enter Student Name: ").strip().title()

    # Validate Name
    if not validate_name(name):
        print("❌ Invalid Name.")
        return

    # Get Student Age
    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("❌ Age must be a number.")
        return

    # Validate Age
    if not validate_age(age):
        print("❌ Age must be between 16 and 35.")
        return

    # Get Gender
    gender = input("Enter Gender: ").strip().title()

    # Validate Gender
    if not validate_gender(gender):
        print("❌ Gender must be Male, Female or Other.")
        return

    # Get Course
    course = input("Enter Course: ").strip().upper()

    # Validate Course
    if not validate_course(course):
        print("❌ Invalid Course.")
        return

    # Get Phone Number
    phone = input("Enter Phone Number: ").strip()

    # Validate Phone Number
    if not validate_phone(phone):
        print("❌ Phone number must contain exactly 10 digits.")
        return

    # Check Duplicate Phone Number
    cursor.execute(
        "SELECT * FROM students WHERE phone=%s",
        (phone,)
    )

    if cursor.fetchone():
        print("❌ Phone number already exists.")
        return

    # Get Email
    email = input("Enter Email: ").strip()

    # Validate Email (if entered)
    if email != "" and not validate_email(email):
        print("❌ Invalid Email.")
        return

    # Check Duplicate Email (Ignore if left blank)
    if email != "":
        cursor.execute(
            "SELECT * FROM students WHERE email=%s",
            (email,)
        )

        if cursor.fetchone():
            print("❌ Email already exists.")
            return

    # Get Address
    address = input("Enter Address: ").strip()

    # Validate Address
    if not validate_address(address):
        print("❌ Invalid Address.")
        return

    # Get Year
    try:
        year = int(input("Enter Year (1-4): "))
    except ValueError:
        print("❌ Year must be a number.")
        return

    if not validate_year(year):
        print("❌ Year must be between 1 and 4.")
        return

    # Get Semester
    try:
        semester = int(input("Enter Semester (1-8): "))
    except ValueError:
        print("❌ Semester must be a number.")
        return

    if not validate_semester(semester):
        print("❌ Semester must be between 1 and 8.")
        return

    # Get Marks
    try:
        marks = int(input("Enter Marks: "))
    except ValueError:
        print("❌ Marks must be a number.")
        return

    if not validate_marks(marks):
        print("❌ Marks must be between 0 and 100.")
        return

    # Get CGPA
    try:
        cgpa = float(input("Enter CGPA: "))
    except ValueError:
        print("❌ CGPA must be a number.")
        return

    if not validate_cgpa(cgpa):
        print("❌ CGPA must be between 0.0 and 10.0.")
        return

    # SQL Query
    query = """
    INSERT INTO students
    (
        name,
        age,
        gender,
        course,
        phone,
        email,
        address,
        year,
        semester,
        marks,
        cgpa
    )
    VALUES
    (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    # Values
    values = (
        name,
        age,
        gender,
        course,
        phone,
        email,
        address,
        year,
        semester,
        marks,
        cgpa
    )

    # Execute Query
    cursor.execute(query, values)

    # Save Changes
    connection.commit()

    # Success Message
    print("✅ Student Added Successfully!")

# ==========================================
# Function to Display All Students
# ==========================================
def view_students():

    # SQL Query
    query = "SELECT * FROM students"

    # Execute Query
    cursor.execute(query)

    # Fetch All Records
    students = cursor.fetchall()

    # Check if Records Exist
    if not students:
        print("❌ No students found.")
        return

    # Display Heading
    print("\n")
    print("=" * 130)
    print(" " * 50 + "STUDENT LIST")
    print("=" * 130)

    print(
        f"{'ID':<5}"
        f"{'Name':<20}"
        f"{'Age':<6}"
        f"{'Gender':<10}"
        f"{'Course':<10}"
        f"{'Year':<8}"
        f"{'Semester':<10}"
        f"{'Marks':<8}"
        f"{'CGPA':<8}"
        f"{'Phone':<15}"
    )

    print("=" * 130)

    # Display Student Records
    for student in students:

        print(
            f"{student[0]:<5}"
            f"{student[1]:<20}"
            f"{student[2]:<6}"
            f"{student[3]:<10}"
            f"{student[4]:<10}"
            f"{student[8] if student[8] is not None else 'N/A':<8}"
            f"{student[9] if student[9] is not None else 'N/A':<10}"
            f"{student[10] if student[10] is not None else 'N/A':<8}"
            f"{student[11] if student[11] is not None else 'N/A':<8}"
            f"{student[5]:<15}"
        )

    print("=" * 130)

# ==========================================
# Function to Search Student by ID
# ==========================================
def search_student():

    # Get Student ID
    try:
        student_id = int(input("Enter Student ID: "))
    except ValueError:
        print("❌ Student ID must be a number.")
        return

    # Validate Student ID
    if not validate_student_id(student_id):
        print("❌ Invalid Student ID.")
        return

    # SQL Query
    query = "SELECT * FROM students WHERE id = %s"

    # Execute Query
    cursor.execute(query, (student_id,))

    # Fetch Record
    student = cursor.fetchone()

    # Check Record
    if student:

        print("\n" + "=" * 45)
        print("          STUDENT DETAILS")
        print("=" * 45)

        print(f"ID         : {student[0]}")
        print(f"Name       : {student[1]}")
        print(f"Age        : {student[2]}")
        print(f"Gender     : {student[3]}")
        print(f"Course     : {student[4]}")
        print(f"Phone      : {student[5]}")
        print(f"Email      : {student[6] if student[6] else 'N/A'}")
        print(f"Address    : {student[7] if student[7] else 'N/A'}")
        print(f"Year       : {student[8] if student[8] is not None else 'N/A'}")
        print(f"Semester   : {student[9] if student[9] is not None else 'N/A'}")
        print(f"Marks      : {student[10] if student[10] is not None else 'N/A'}")
        print(f"CGPA       : {student[11] if student[11] is not None else 'N/A'}")

        print("=" * 45)

    else:
        print("❌ Student not found.")


# ==========================================
# Function to Search Students by Name
# ==========================================
def search_student_by_name():

    # Get Student Name
    name = input("Enter Student Name: ").strip().title()

    # Validate Name
    if not validate_name(name):
        print("❌ Invalid Name.")
        return

    # SQL Query
    query = "SELECT * FROM students WHERE name LIKE %s"

    # Execute Query
    cursor.execute(query, ("%" + name + "%",))

    # Fetch Matching Records
    students = cursor.fetchall()

    # Check Records
    if not students:
        print("❌ No student found.")
        return

    # Display Heading
    print("\n")
    print("=" * 130)
    print(" " * 45 + "SEARCH RESULTS")
    print("=" * 130)

    print(
        f"{'ID':<5}"
        f"{'Name':<20}"
        f"{'Age':<6}"
        f"{'Gender':<10}"
        f"{'Course':<10}"
        f"{'Year':<8}"
        f"{'Semester':<10}"
        f"{'Marks':<8}"
        f"{'CGPA':<8}"
        f"{'Phone':<15}"
    )

    print("=" * 130)

    # Display Matching Students
    for student in students:
        print(
            f"{student[0]:<5}"
            f"{student[1]:<20}"
            f"{student[2]:<6}"
            f"{student[3]:<10}"
            f"{student[4]:<10}"
            f"{student[8] if student[8] is not None else 'N/A':<8}"
            f"{student[9] if student[9] is not None else 'N/A':<10}"
            f"{student[10] if student[10] is not None else 'N/A':<8}"
            f"{student[11] if student[11] is not None else 'N/A':<8}"
            f"{student[5]:<15}"
        )

    print("=" * 130)

# ==========================================
# Function to Count Total Students
# ==========================================
def count_students():

    # SQL Query
    query = "SELECT COUNT(*) FROM students"

    # Execute Query
    cursor.execute(query)

    # Fetch Result
    total = cursor.fetchone()[0]

    # Display Total Students
    print("\n" + "=" * 35)
    print("      STUDENT STATISTICS")
    print("=" * 35)
    print(f"Total Students : {total}")
    print("=" * 35)


# ==========================================
# Function to View Students by Course
# ==========================================
def view_students_by_course():

    # Get Course Name
    course = input("Enter Course: ").strip().upper()

    # Validate Course
    if not validate_course(course):
        print("❌ Invalid Course.")
        return

    # SQL Query
    query = "SELECT * FROM students WHERE UPPER(course) = %s"

    # Execute Query
    cursor.execute(query, (course,))

    # Fetch Records
    students = cursor.fetchall()

    # Check Records
    if not students:
        print("❌ No students found in this course.")
        return

    # Display Heading
    print("\n")
    print("=" * 130)
    print(f"{'ID':<5}{'Name':<20}{'Age':<6}{'Gender':<10}{'Course':<10}{'Year':<8}{'Semester':<10}{'Marks':<8}{'CGPA':<8}{'Phone':<15}")
    print("=" * 130)

    # Display Students
    for student in students:
        print(
            f"{student[0]:<5}"
            f"{student[1]:<20}"
            f"{student[2]:<6}"
            f"{student[3]:<10}"
            f"{student[4]:<10}"
            f"{student[8] if student[8] is not None else 'N/A':<8}"
            f"{student[9] if student[9] is not None else 'N/A':<10}"
            f"{student[10] if student[10] is not None else 'N/A':<8}"
            f"{student[11] if student[11] is not None else 'N/A':<8}"
            f"{student[5]:<15}"
        )

    print("=" * 130)

# ==============================
# Function to Update Student
# ==============================
def update_student():


    # Get Student ID
    try:
        student_id = int(input("Enter Student ID to update: "))

    except ValueError:
        print("❌ Student ID must be a number.")
        return

    # Check whether student exists
    query = "SELECT * FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if not student:
        print("❌ Student ID not found.")
        return

    # Display Missing Details

    missing_fields = []

    if not student[1]:
        missing_fields.append("Name")

    if student[2] is None:
        missing_fields.append("Age")

    if not student[3]:
        missing_fields.append("Gender")

    if not student[4]:
        missing_fields.append("Course")

    if not student[5]:
        missing_fields.append("Phone")

    if not student[6]:
        missing_fields.append("Email")

    if not student[7]:
        missing_fields.append("Address")

    if student[8] is None:
        missing_fields.append("Year")

    if student[9] is None:
        missing_fields.append("Semester")

    if student[10] is None:
        missing_fields.append("Marks")

    if student[11] is None:
        missing_fields.append("CGPA")

    print("\n" + "=" * 45)
    print("          STUDENT DETAILS")
    print("=" * 45)

    print(f"ID         : {student[0]}")
    print(f"Name       : {student[1]}")
    print(f"Age        : {student[2]}")
    print(f"Gender     : {student[3]}")
    print(f"Course     : {student[4]}")
    print(f"Phone      : {student[5]}")
    print(f"Email      : {student[6] if student[6] else 'N/A'}")
    print(f"Address    : {student[7] if student[7] else 'N/A'}")
    print(f"Year       : {student[8] if student[8] is not None else 'N/A'}")
    print(f"Semester   : {student[9] if student[9] is not None else 'N/A'}")
    print(f"Marks      : {student[10] if student[10] is not None else 'N/A'}")
    print(f"CGPA       : {student[11] if student[11] is not None else 'N/A'}")

    if missing_fields:
        print(f"\nMissing Details : {', '.join(missing_fields)}")
    else:
        print("\nMissing Details : None")

    print("=" * 45)


    # Update Menu

    print("\n============= UPDATE MENU =============")
    print("1. Update Name")
    print("2. Update Age")
    print("3. Update Gender")
    print("4. Update Course")
    print("5. Update Phone")
    print("6. Update Email")
    print("7. Update Address")
    print("8. Update Year")
    print("9. Update Semester")
    print("10. Update Marks")
    print("11. Update CGPA")
    print("12. Update All Details")
    print("13. Update Missing Details")
    print("14. Exit")

    choice = input("Enter your choice: ")

    # Update Name
    if choice == "1":

        name = input("Enter New Name: ").strip().title()

        if not validate_name(name):
            print("❌ Invalid Name.")
            return

        cursor.execute(
            "UPDATE students SET name=%s WHERE id=%s",
            (name, student_id)
        )

    # Update Age
    elif choice == "2":

        try:
            age = int(input("Enter New Age: "))
        except ValueError:
            print("❌ Age must be a number.")
            return

        if not validate_age(age):
            print("❌ Age must be between 16 and 35.")
            return


        cursor.execute(
            "UPDATE students SET age=%s WHERE id=%s",
            (age, student_id)
        )

    # Update Gender
    elif choice == "3":

        gender = input("Enter New Gender: ").strip().title()

        if not validate_gender(gender):
            print("❌ Gender must be Male, Female or Other.")
            return

        cursor.execute(
            "UPDATE students SET gender=%s WHERE id=%s",
            (gender, student_id)
        )

    # Update Course
    elif choice == "4":

        course = input("Enter New Course: ").strip().upper()

        if not validate_course(course):
            print("❌ Invalid Course.")
            return

        cursor.execute(
            "UPDATE students SET course=%s WHERE id=%s",
            (course, student_id)
        )

    # Update Phone
    elif choice == "5":

        phone = input("Enter New Phone: ").strip()

        if not validate_phone(phone):
            print("❌ Phone number must contain exactly 10 digits.")
            return

        cursor.execute(
            "SELECT * FROM students WHERE phone=%s AND id!=%s",
            (phone, student_id)
        )

        if cursor.fetchone():
            print("❌ Phone number already exists.")
            return

        cursor.execute(
            "UPDATE students SET phone=%s WHERE id=%s",
            (phone, student_id)
        )

    # Update Email
    elif choice == "6":

        email = input("Enter New Email: ").strip()

        if email != "" and not validate_email(email):
            print("❌ Invalid Email.")
            return

        cursor.execute(
            "SELECT * FROM students WHERE email=%s AND id!=%s",
            (email, student_id)
        )

        if cursor.fetchone():
            print("❌ Email already exists.")
            return

        cursor.execute(
            "UPDATE students SET email=%s WHERE id=%s",
            (email, student_id)
        )

    # Update Address
    elif choice == "7":

        address = input("Enter New Address: ").strip()

        if not validate_address(address):
            print("❌ Invalid Address.")
            return

        cursor.execute(
            "UPDATE students SET address=%s WHERE id=%s",
            (address, student_id)
        )

    # Update Year
    elif choice == "8":

        try:
            year = int(input("Enter New Year: "))
        except ValueError:
            print("❌ Year must be a number.")
            return

        if not validate_year(year):
            print("❌ Year must be between 1 and 4.")
            return

        cursor.execute(
            "UPDATE students SET year=%s WHERE id=%s",
            (year, student_id)
        )

    # Update Semester
    elif choice == "9":

        try:
            semester = int(input("Enter New Semester: "))
        except ValueError:
            print("❌ Semester must be a number.")
            return

        if not validate_semester(semester):
            print("❌ Semester must be between 1 and 8.")
            return

        cursor.execute(
            "UPDATE students SET semester=%s WHERE id=%s",
            (semester, student_id)
        )

    # Update Marks
    elif choice == "10":

        try:
            marks = int(input("Enter New Marks: "))
        except ValueError:
            print("❌ Marks must be a number.")
            return

        if not validate_marks(marks):
            print("❌ Marks must be between 0 and 100.")
            return

        query = """
        UPDATE students
        SET marks=%s
        WHERE id=%s
        """

        cursor.execute(query, (marks, student_id))

    # Update CGPA

    elif choice == "11":

        try:
            cgpa = float(input("Enter New CGPA: "))
        except ValueError:
            print("❌ CGPA must be a number.")
            return

        if not validate_cgpa(cgpa):
            print("❌ CGPA must be between 0.0 and 10.0.")
            return

        query = """
        UPDATE students
        SET cgpa=%s
        WHERE id=%s
        """

        cursor.execute(query, (cgpa, student_id))


    # Update All Details

    elif choice == "12":

        print("\nEnter New Student Details")

        try:
            name = input("Enter New Name: ").strip().title()
            age = int(input("Age: "))
            gender = input("Enter New Gender: ").strip().title()
            course = input("Enter New Course: ").strip().upper()
            phone = input("Enter New Phone: ").strip()
            email = input("Enter New Email: ").strip()
            address = input("Enter New Address: ").strip()
            year = int(input("Year: "))
            semester = int(input("Semester: "))
            marks = int(input("Marks: "))
            cgpa = float(input("CGPA: "))

        except ValueError:
            print("❌ Invalid numeric input.")
            return

        # Validate Name
        if not validate_name(name):
            print("❌ Invalid Name.")
            return

        # Validate Age
        if not validate_age(age):
            print("❌ Age must be between 16 and 35.")
            return

        # Validate Gender
        if not validate_gender(gender):
            print("❌ Gender must be Male, Female or Other.")
            return

        # Validate Course
        if not validate_course(course):
            print("❌ Invalid Course.")
            return

        # Validate Phone
        if not validate_phone(phone):
            print("❌ Phone number must contain exactly 10 digits.")
            return

        # Check Duplicate Phone
        cursor.execute(
            "SELECT * FROM students WHERE phone=%s AND id!=%s",
            (phone, student_id)
        )

        if cursor.fetchone():
            print("❌ Phone number already exists.")
            return

        # Validate Email
        if email != "" and not validate_email(email):
            print("❌ Invalid Email.")
            return

        # Check Duplicate Email (only if email is not blank)
        if email != "":
            cursor.execute(
                "SELECT * FROM students WHERE email=%s AND id!=%s",
                (email, student_id)
            )

            if cursor.fetchone():
                print("❌ Email already exists.")
                return

        # Validate Address
        if not validate_address(address):
            print("❌ Invalid Address.")
            return

        # Validate Year
        if not validate_year(year):
            print("❌ Year must be between 1 and 4.")
            return

        # Validate Semester
        if not validate_semester(semester):
            print("❌ Semester must be between 1 and 8.")
            return

        # Validate Marks
        if not validate_marks(marks):
            print("❌ Marks must be between 0 and 100.")
            return

        # Validate CGPA
        if not validate_cgpa(cgpa):
            print("❌ CGPA must be between 0.0 and 10.0.")
            return

        cursor.execute("""
            UPDATE students
            SET
                name=%s,
                age=%s,
                gender=%s,
                course=%s,
                phone=%s,
                email=%s,
                address=%s,
                year=%s,
                semester=%s,
                marks=%s,
                cgpa=%s
            WHERE id=%s
        """, (
            name,
            age,
            gender,
            course,
            phone,
            email,
            address,
            year,
            semester,
            marks,
            cgpa,
            student_id
        ))


    # Update Missing Details

    elif choice == "13":

        if not missing_fields:
            print("✅ No missing details found.")
            return

        updates = {}

        if "Name" in missing_fields:
            name = input("Enter Name: ").strip().title()

            if not validate_name(name):
                print("❌ Invalid Name.")
                return

            updates["name"] = name

        if "Age" in missing_fields:
            while True:
                try:
                    age = int(input("Enter Age: "))

                    if not validate_age(age):
                        print("❌ Age must be between 16 and 35.")
                        continue

                    updates["age"] = age
                    break

                except ValueError:
                    print("❌ Age must be a number.")

        if "Gender" in missing_fields:
            gender = input("Enter Gender: ").strip().title()

            if not validate_gender(gender):
                print("❌ Gender must be Male, Female or Other.")
                return

            updates["gender"] = gender

        if "Course" in missing_fields:
            course = input("Enter Course: ").strip().upper()

            if not validate_course(course):
                print("❌ Invalid Course.")
                return

            updates["course"] = course

        if "Phone" in missing_fields:
            phone = input("Enter Phone: ").strip()

            if not validate_phone(phone):
                print("❌ Phone number must contain exactly 10 digits.")
                return

            cursor.execute(
                "SELECT * FROM students WHERE phone=%s AND id!=%s",
                (phone, student_id)
            )

            if cursor.fetchone():
                print("❌ Phone number already exists.")
                return

            updates["phone"] = phone

        if "Email" in missing_fields:
            email = input("Enter Email: ").strip()

            if email != "" and not validate_email(email):
                print("❌ Invalid Email.")
                return

            if email != "":
                cursor.execute(
                    "SELECT * FROM students WHERE email=%s AND id!=%s",
                    (email, student_id)
                )

                if cursor.fetchone():
                    print("❌ Email already exists.")
                    return

            updates["email"] = email

        if "Address" in missing_fields:
            address = input("Enter Address: ").strip()

            if not validate_address(address):
                print("❌ Invalid Address.")
                return

            updates["address"] = address

        if "Year" in missing_fields:
            while True:
                try:
                    year = int(input("Enter Year: "))

                    if not validate_year(year):
                        print("❌ Year must be between 1 and 4.")
                        continue

                    updates["year"] = year
                    break

                except ValueError:
                    print("❌ Year must be a number.")

        if "Semester" in missing_fields:
            while True:
                try:
                    semester = int(input("Enter Semester: "))

                    if not validate_semester(semester):
                        print("❌ Semester must be between 1 and 8.")
                        continue

                    updates["semester"] = semester
                    break

                except ValueError:
                    print("❌ Semester must be a number.")

        if "Marks" in missing_fields:
            while True:
                try:
                    marks = int(input("Enter Marks: "))
                    if validate_marks(marks):
                        updates["marks"] = marks
                        break
                    else:
                        print("❌ Marks must be between 0 and 100.")
                except ValueError:
                    print("❌ Marks must be a number.")

        if "CGPA" in missing_fields:
            while True:
                try:
                    cgpa = float(input("Enter CGPA: "))
                    if validate_cgpa(cgpa):
                        updates["cgpa"] = cgpa
                        break
                    else:
                        print("❌ CGPA must be between 0.0 and 10.0.")
                except ValueError:
                    print("❌ CGPA must be a number.")

        set_clause = ", ".join([f"{key}=%s" for key in updates.keys()])
        values = list(updates.values())
        values.append(student_id)

        query = f"UPDATE students SET {set_clause} WHERE id=%s"

        cursor.execute(query, tuple(values))


    # Exit

    elif choice == "14":

        print("Update Cancelled.")
        return

    else:
        print("❌ Invalid Choice.")
        return

    
    # Save Changes

    connection.commit()

    if cursor.rowcount > 0:
        print("\n✅ Student Updated Successfully!")
    else:
        print("\n❌ No changes were made.")

# ==============================
# Function to Delete Student
# ==============================
def delete_student():

    # Get Student ID
    try:
        student_id = int(input("Enter Student ID to Delete: "))

    except ValueError:
        print("❌ Student ID must be a number.")
        return

    # Check whether student exists
    query = "SELECT * FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if not student:
        print("❌ Student ID not found.")
        return

    # Display Student Details
    print("\n" + "=" * 45)
    print("          STUDENT DETAILS")
    print("=" * 45)

    print(f"ID         : {student[0]}")
    print(f"Name       : {student[1]}")
    print(f"Age        : {student[2]}")
    print(f"Gender     : {student[3]}")
    print(f"Course     : {student[4]}")
    print(f"Phone      : {student[5]}")
    print(f"Email      : {student[6] if student[6] else 'N/A'}")
    print(f"Address    : {student[7] if student[7] else 'N/A'}")
    print(f"Year       : {student[8] if student[8] is not None else 'N/A'}")
    print(f"Semester   : {student[9] if student[9] is not None else 'N/A'}")
    print(f"Marks      : {student[10] if student[10] is not None else 'N/A'}")
    print(f"CGPA       : {student[11] if student[11] is not None else 'N/A'}")

    print("=" * 45)

    # Confirmation
    confirm = input("\nAre you sure you want to delete this student? (Y/N): ").strip().lower()

    if confirm not in ("y", "yes"):
        print("❌ Delete Cancelled.")
        return

    # Delete Query
    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    # Save Changes
    connection.commit()

    # Success Message
    if cursor.rowcount > 0:
        print("\n✅ Student Deleted Successfully!")
    else:
        print("\n❌ No student was deleted.")


# ==============================
# Function to View Students with Missing Details
# ==============================
def view_students_with_missing_details():

    # Fetch all student records
    query = "SELECT * FROM students"

    cursor.execute(query)

    students = cursor.fetchall()

    # Check if table is empty
    if not students:
        print("❌ No student records found.")
        return

    print("\n" + "=" * 70)
    print("             STUDENTS WITH MISSING DETAILS")
    print("=" * 70)

    total_missing = 0

    # Check every student
    for student in students:

        missing_fields = []

        # Check Name
        if not student[1]:
            missing_fields.append("Name")

        # Check Age
        if student[2] is None:
            missing_fields.append("Age")

        # Check Gender
        if not student[3]:
            missing_fields.append("Gender")

        # Check Course
        if not student[4]:
            missing_fields.append("Course")

        # Check Phone
        if not student[5]:
            missing_fields.append("Phone")

        # Check Email
        if not student[6]:
            missing_fields.append("Email")

        # Check Address
        if not student[7]:
            missing_fields.append("Address")

        # Check Year
        if student[8] is None:
            missing_fields.append("Year")

        # Check Semester
        if student[9] is None:
            missing_fields.append("Semester")

        # Check Marks
        if student[10] is None:
            missing_fields.append("Marks")

        # Check CGPA
        if student[11] is None:
            missing_fields.append("CGPA")

        # Display students with missing details
        if missing_fields:

            total_missing += 1

            print(f"\nStudent ID : {student[0]}")
            print(f"Name       : {student[1]}")
            print(f"Missing    : {', '.join(missing_fields)}")
            print("-" * 70)

    # Final Result
    if total_missing == 0:
        print("\n✅ No students have missing details.")
    else:
        print(f"\nTotal Students with Missing Details : {total_missing}")

    print("=" * 70)