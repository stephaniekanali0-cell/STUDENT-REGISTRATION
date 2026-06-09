from Models.Person import Person
import json

class Student(Person):
    def __init__(self, student_id, name, email, phone_number):
        super().__init__(name, email, phone_number)
        self.student_id = student_id

    def __repr__(self):
        return f"Student(student_id={self.student_id!r}, name={self.name!r}, email={self.email!r}, Phone_Number={self.phone_number!r})"

    @classmethod
    def load_students(cls):
        with open("data/Student.json", "r") as file:
            Student_data = json.load(file)
            students =  []
            for student in Student_data:
                students.append(
                    cls(
                    student["Student_ID"], 
                    student["Name"], 
                    student["Email"], 
                    student["Phone_Number"]))
                
        return students
