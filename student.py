# Ayotomiwa Pereao - ITS 211 Final Project
# Student class: stores information about one student.
class Student:
    def __init__(self, student_id, name, major, year):
        self.student_id = student_id
        self.name = name
        self.major = major
        self.set_year(year)

    # Return a readable description when print() is called.
    def __str__(self):
        return f'{self.student_id} - {self.name}, {self.major}, Year {self.year}'

    def get_student_id(self):
        return self.student_id

    def get_name(self):
        return self.name

    def get_major(self):
        return self.major

    def set_major(self, major):
        self.major = major

    def get_year(self):
        return self.year

    def set_year(self, year):
        if year < 1 or year > 4:
            raise ValueError('Academic year must be between 1 and 4.')
        self.year = year
