class SchoolSystem:
    def __init__(self):
        self.students = []
        self.courses = []
        self.registrations = []

    def add_student(self, student):
        if any(existing.student_id == student.student_id for existing in self.students):
            print(f"Student {student.student_id} already exists.")
            return
        self.students.append(student)

    def add_course(self, course):
        if any(existing.course_id == course.course_id for existing in self.courses):
            print(f"Course {course.course_id} already exists.")
            return
        self.courses.append(course)

    def get_student(self, student_id):
        return next((student for student in self.students if student.student_id == student_id), None)

    def get_course(self, course_id):
        return next((course for course in self.courses if course.course_id == course_id), None)

    def register_student(self, student_id, course_id):
        student = self.get_student(student_id)
        course = self.get_course(course_id)

        if student is None:
            print("Student does not exist")
            return False
        if course is None:
            print("Course does not exist")
            return False
        if (student_id, course_id) in self.registrations:
            print("Student is already registered for that course")
            return False

        registered_count = sum(1 for _, cid in self.registrations if cid == course_id)
        if course.capacity is not None and registered_count >= course.capacity:
            print("Course is full")
            return False

        self.registrations.append((student_id, course_id))
        return True

    def view_students(self):
        for student in self.students:
            print(
                f"Student_ID: {student.student_id}, Name: {student.name}, Email: {student.email}, Phone Number: {student.phone_number}"
            )

    def view_courses(self):
        for course in self.courses:
            print(
                f"Course_ID: {course.course_id}, Name: {course.course_name}, Trainer: {course.trainer_name}, Capacity: {course.capacity}"
            )

    def view_registrations(self):
        for student_id, course_id in self.registrations:
            print(f"Student_ID: {student_id} is registered for Course_ID: {course_id}")

