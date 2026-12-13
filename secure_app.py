# ==========================================
# CodeAlpha - Secure Coding Review
# Student Registration System
# Improved Version
# ==========================================

from email_validator import validate_email as check_email
from email_validator import EmailNotValidError


# Name validation
def validate_name(name):

    name = name.strip()

    return (
        2 <= len(name) <= 50
        and all(
            char.isalpha() or char in " -'"
            for char in name
        )
        and any(char.isalpha() for char in name)
    )


# Email validation
def validate_email(email):

    try:

        check_email(
            email,
            check_deliverability=False
        )

        return True

    except EmailNotValidError:

        return False


# Age validation
def validate_age(age):

    try:

        age = int(age)

        return 1 <= age <= 120

    except ValueError:

        return False


# Email masking
def mask_email(email):

    username, domain = email.rsplit("@", 1)

    return username[0] + "***@" + domain


# Student registration
def register_student():

    print("=" * 45)
    print("    SECURE STUDENT REGISTRATION SYSTEM")
    print("=" * 45)

    # Student name
    while True:

        name = input("Enter student name: ").strip()

        if validate_name(name):
            break

        print("Invalid name. Please try again.")


    # Student email
    while True:

        email = input("Enter email address: ").strip()

        if validate_email(email):
            break

        print("Invalid email format. Please try again.")


    # Student age
    while True:

        age = input("Enter student age: ").strip()

        if validate_age(age):
            age = int(age)
            break

        print("Invalid age. Enter a number between 1 and 120.")


    # Student information
    student = {
        "name": name,
        "email": email,
        "age": age
    }


    # Registration summary
    print("\nRegistration Successful!")

    print("-" * 45)
    print("Student Information")
    print("-" * 45)

    print("Name:", student["name"])
    print("Email:", mask_email(student["email"]))
    print("Age:", student["age"])

    print("-" * 45)


if __name__ == "__main__":
    register_student()