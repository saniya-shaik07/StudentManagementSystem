import csv

from database import cursor


# ==============================
# Function to Export Students to CSV
# ==============================
def export_students_to_csv():

    # Fetch all student records
    query = "SELECT * FROM students"

    cursor.execute(query)

    students = cursor.fetchall()

    # Check if records exist
    if not students:
        print("❌ No student records found.")
        return

    # Create CSV file
    with open("students.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Write column headings
        writer.writerow([
            "ID",
            "Name",
            "Age",
            "Gender",
            "Course",
            "Phone",
            "Email",
            "Address",
            "Year",
            "Semester",
            "Marks",
            "CGPA"
        ])

        # Write student records
        writer.writerows(students)

    print("\n✅ Students exported successfully!")
    print("📄 File created: students.csv")
