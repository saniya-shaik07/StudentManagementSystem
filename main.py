# ==============================
# Student Management System
# Main Program
# ==============================


# Import Student Functions
from student import (
    add_student,
    view_students,
    search_student,
    search_student_by_name,
    count_students,
    view_students_by_course,
    update_student,
    delete_student,
    view_students_with_missing_details
)

# Import CSV Export Function
from export import export_students_to_csv

# Import Login Function
from login import login


# ==============================
# Display Main Menu
# ==============================
def display_menu():

    print("\n" + "=" * 45)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student by ID")
    print("4. Search Student by Name")
    print("5. Count Students")
    print("6. View Students by Course")
    print("7. Update Student")
    print("8. Delete Student")
    print("9. Export Students to CSV")
    print("10. View Students with Missing Details")
    print("11. Exit")

    print("=" * 45)


# ==============================
# Login
# ==============================
if not login():
    print("❌ Access Denied!")
    exit()


# ==============================
# Main Program
# ==============================
while True:

    display_menu()

    choice = input("Enter your choice: ").strip()

    try:

        # Add Student
        if choice == "1":
            add_student()

        # View Students
        elif choice == "2":
            view_students()

        # Search Student by ID
        elif choice == "3":
            search_student()

        # Search Student by Name
        elif choice == "4":
            search_student_by_name()

        # Count Students
        elif choice == "5":
            count_students()

        # View Students by Course
        elif choice == "6":
            view_students_by_course()

        # Update Student
        elif choice == "7":
            update_student()

        # Delete Student
        elif choice == "8":
            delete_student()

        # Export Students to CSV
        elif choice == "9":
            export_students_to_csv()

        # View Students with Missing Details
        elif choice == "10":
            view_students_with_missing_details()

        # Exit
        elif choice == "11":
            print("\n✅ Thank you for using Student Management System.")
            print("👋 Goodbye!")
            break

        # Invalid Choice
        else:
            print("❌ Invalid Choice.")

    except Exception as e:
        print(f"\n❌ Error: {e}")

    input("\nPress Enter to continue...")




