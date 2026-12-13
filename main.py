from student import Student, add_student, display_students, search_student


def main():
    add_student(Student(101, "Gopika", 20, "MCA"))
    add_student(Student(102, "Anu", 21, "BCA"))

    print("STUDENT MANAGEMENT SYSTEM")
    print("=========================")

    print("\nAll Students:")
    display_students()

    print("\nSearching for student ID 101:")
    search_student(101)


if __name__ == "__main__":
    main()
