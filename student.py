class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")


students = []


def add_student(student):
    students.append(student)


def display_students():
    if not students:
        print("No students found.")
        return

    for student in students:
        student.display()
        print("--------------------")


def search_student(student_id):
    for student in students:
        if student.student_id == student_id:
            student.display()
            return

    print("Student not found.")


def display_course(student):
    print("Course:", student.course)
def count_students():
    print("Total Students:", len(students))