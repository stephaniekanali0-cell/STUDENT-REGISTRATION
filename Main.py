from Models.Student import Student
from Models.Course import Course
class School_Registration_System:
    def __init__(self):
        self.students = []
        self.courses = []
        self.registrations = []

    def add_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

    def register_student(self, student_id, course_id):
        self.registrations.append((student_id, course_id ,))

    def view_students(self):
        for s in self.students:
            print(s)

    def view_courses(self):
        for c in self.courses:
            print(c)

    def view_registrations(self):
        for r in self.registrations:
            print(r)


system = School_Registration_System()
for student in Student.load_students():
    
    system.add_student(student)
    print("Students in system:", len(system.students))

for course in Course.load_courses():
    system.add_course(course)



while True:
    print("\nWelcome to the student registration system!")
    print("1.view students")
    print("2.view courses")
    print("3.view registrations")
    print("4.register a student for a course")
    print("5.exit")
    choice = input("Enter your choice:")
    if choice == "1":
        system.view_students()
    elif choice == "2":
        system.view_courses()
    elif choice == "3":
        system.view_registrations()
    elif choice == "4":
        student_ID = int(input("Enter student_ID: "))
        course_ID = int(input("Enter course_ID: "))
        system.register_student(student_ID, course_ID)
    elif choice == "5":
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

