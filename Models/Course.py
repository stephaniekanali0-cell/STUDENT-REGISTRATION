class Course:
    def __init__(self, course_id, course_name, trainer_name, capacity):
        self.course_id = course_id
        self.course_name = course_name
        self.trainer_name = trainer_name
        self.capacity = capacity

    def __repr__(self):
        return f"Course(course_id={self.course_id!r}, course_name={self.course_name!r}, trainer_name={self.trainer_name!r}, capacity={self.capacity!r})"