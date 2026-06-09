from Models.Person import Person

class Student(Person):
    def __init__(self, student_id, name, email, phone_number):
        super().__init__(name, email, phone_number)
        self.student_id = student_id

    def __repr__(self):
        return f"Student(student_id={self.student_id!r}, name={self.name!r}, email={self.email!r}, phone_number={self.phone_number!r})"

