# ==============================
# Validation Functions
# ==============================

import re


# ------------------------------
# Validate Student ID
# ------------------------------
def validate_student_id(student_id):
    return isinstance(student_id, int) and student_id > 0


# ------------------------------
# Validate Student Name
# ------------------------------
def validate_name(name):
    return len(name.strip()) >= 3 and name.replace(" ", "").isalpha()


# ------------------------------
# Validate Age
# ------------------------------
def validate_age(age):
    return 16 <= age <= 35


# ------------------------------
# Validate Gender
# ------------------------------
def validate_gender(gender):
    gender = gender.strip().lower()
    return gender in ["male", "female", "other"]


# ------------------------------
# Validate Course
# ------------------------------
def validate_course(course):
    return len(course.strip()) >= 2 and course.replace(" ", "").isalpha()


# ------------------------------
# Validate Year
# ------------------------------
def validate_year(year):
    return 1 <= year <= 4


# ------------------------------
# Validate Semester
# ------------------------------
def validate_semester(semester):
    return 1 <= semester <= 8


# ------------------------------
# Validate Marks
# ------------------------------
def validate_marks(marks):
    return 0 <= marks <= 100


# ------------------------------
# Validate CGPA
# ------------------------------
def validate_cgpa(cgpa):
    return 0.0 <= cgpa <= 10.0


# ------------------------------
# Validate Email
# ------------------------------
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


# ------------------------------
# Validate Phone Number
# ------------------------------
def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10


# ------------------------------
# Validate Address
# ------------------------------
def validate_address(address):
    return len(address.strip()) >= 3