# Ayotomiwa Pereao - ITS 211 Final Project
# Classroom class: manages a list of Student objects.
class Classroom:
    def __init__(self, room_number, course_name, instructor, capacity):
        self.room_number = room_number
        self.course_name = course_name
        self.instructor = instructor
        self.students = []
        self.set_capacity(capacity)

    def __str__(self):
        return f'{self.room_number} - {self.course_name} | {self.instructor} | {len(self)}/{self.capacity} enrolled'

    # Allows len(classroom) to return the enrollment count.
    def __len__(self):
        return len(self.students)

    def get_capacity(self):
        return self.capacity

    def set_capacity(self, capacity):
        if capacity <= 0 or capacity < len(self.students):
            raise ValueError('Capacity must be positive and at least the enrollment count.')
        self.capacity = capacity

    def add_student(self, student):
        if student in self.students:
            raise ValueError('Student is already enrolled.')
        if len(self) >= self.capacity:
            raise ValueError('Classroom is full.')
        self.students.append(student)

    def remove_student(self, student):
        if student not in self.students:
            raise ValueError('Student is not enrolled in this classroom.')
        self.students.remove(student)

    def available_seats(self):
        return self.capacity - len(self)

    def display_students(self):
        print(self)
        print('Available seats:', self.available_seats())
        for student in self.students:
            print(student)
