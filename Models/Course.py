import json
class Course:
    def __init__(self, course_id, course_name, trainer_name, capacity):
        self.course_id = course_id
        self.course_name = course_name
        self.trainer_name = trainer_name
        self.capacity = capacity

    def __repr__(self):
        return f"Course(course_id={self.course_id!r}, course_name={self.course_name!r}, trainer_name={self.trainer_name!r}, Capacity={self.capacity!r})"

    @classmethod
    def load_courses(cls):
        with open("data/Courses.json", "r") as file:
            Courses_data = json.load(file)
            courses = []
            for course in Courses_data:
                courses.append(
                    cls(
                               course["Course_ID"], 
                                course["Course_Name"], 
                                course["Trainer"], 
                                course["Capacity"]
                                )
                                )

        return courses

