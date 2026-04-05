class Student:
    def __init__(self, student_id, name, math_mark=0.0, science_mark=0.0, english_mark=0.0):
        """Initializes a Student object. Uses OOP concepts to encapsulate student data."""
        self.student_id = student_id
        self.name = name
        self.math_mark = math_mark
        self.science_mark = science_mark
        self.english_mark = english_mark

    def get_total_marks(self):
        """Calculates total marks."""
        return self.math_mark + self.science_mark + self.english_mark

    def get_average(self):
        """Calculates average marks."""
        return self.get_total_marks() / 3.0

    def get_result_status(self):
        """Determines if the student passed or failed (assuming 40 is passing average)."""
        if self.get_average() >= 40:
            return "Pass"
        return "Fail"
