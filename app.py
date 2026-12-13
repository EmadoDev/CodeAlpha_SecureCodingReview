# ==========================================
# CodeAlpha - Secure Coding Review
# Student Registration System
# Educational Baseline Version
# ==========================================


def register_student():

    print("=" * 45)
    print("       STUDENT REGISTRATION SYSTEM")
    print("=" * 45)

    # Get student information
    name = input("Enter student name: ")
    email = input("Enter email address: ")
    age = input("Enter student age: ")

    # Convert age to integer
    age = int(age)

    # Create student record
    student = {
        "name": name,
        "email": email,
        "age": age
    }

    # Display student information
    print("\nRegistration Successful!")

    print("-" * 45)
    print("Student Information")
    print("-" * 45)

    print("Name:", student["name"])
    print("Email:", student["email"])
    print("Age:", student["age"])

    print("-" * 45)


# Start application

if __name__ == "__main__":
    register_student()