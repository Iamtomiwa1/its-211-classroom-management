# Ayotomiwa Pereao - ITS 211 Final Project
# Main program: loads records, displays a menu and saves changes.
from student import Student
from classroom import Classroom
import os

# Dictionaries connect unique IDs to objects.
students = {}
classrooms = {}

# Use the folder containing this program for the data files.
folder = os.path.dirname(os.path.abspath(__file__))

def load_data():
    # Load students and classrooms before connecting enrollment records.
    with open(os.path.join(folder, 'students.txt'), 'r') as file:
        for line in file:
            sid, name, major, year = line.strip().split('|')
            if sid in students:
                raise ValueError('Duplicate student ID in file.')
            students[sid] = Student(sid, name, major, int(year))
    with open(os.path.join(folder, 'classrooms.txt'), 'r') as file:
        for line in file:
            room, course, instructor, capacity = line.strip().split('|')
            if room in classrooms:
                raise ValueError('Duplicate room number in file.')
            classrooms[room] = Classroom(room, course, instructor, int(capacity))
    with open(os.path.join(folder, 'enrollments.txt'), 'r') as file:
        for line in file:
            room, sid = line.strip().split('|')
            classrooms[room].add_student(students[sid])

def save_data():
    # Write current records back to the three text files.
    with open(os.path.join(folder, 'students.txt'), 'w') as file:
        for s in students.values():
            file.write(f'{s.get_student_id()}|{s.get_name()}|{s.get_major()}|{s.get_year()}\n')
    with open(os.path.join(folder, 'classrooms.txt'), 'w') as file:
        for c in classrooms.values():
            file.write(f'{c.room_number}|{c.course_name}|{c.instructor}|{c.get_capacity()}\n')
    with open(os.path.join(folder, 'enrollments.txt'), 'w') as file:
        for c in classrooms.values():
            for s in c.students:
                file.write(f'{c.room_number}|{s.get_student_id()}\n')
    print('Information saved.')

def read_text(prompt):
    # Prevent empty fields or characters that would break the file format.
    value = input(prompt).strip()
    if not value or '|' in value:
        raise ValueError('Enter a nonempty value without the | character.')
    return value

def main():
    try:
        load_data()
    except (OSError, ValueError, KeyError) as error:
        print('Cannot load data:', error)
        print('Check the input files before restarting. No files were changed.')
        return

    while True:
        print('\n===== University Classroom Management =====')
        print('1. Add student\n2. Remove student\n3. Create classroom')
        print('4. Enroll student\n5. View all students\n6. View all classrooms')
        print('7. View classroom enrollment\n8. Save information\n9. Exit')
        print('10. Remove enrollment\n11. Update student\n12. Update capacity')
        choice = input('Enter your choice: ')
        try:
            if choice == '1':
                sid = read_text('Student ID: ')
                if sid in students:
                    raise ValueError('Student ID already exists.')
                name = read_text('Name: ')
                major = read_text('Major: ')
                year = int(input('Academic year (1-4): '))
                students[sid] = Student(sid, name, major, year)
                print('Student added.')
            elif choice == '2':
                sid = input('Student ID: ')
                s = students[sid]
                # Remove enrollment references before deleting the student.
                for c in classrooms.values():
                    if s in c.students:
                        c.remove_student(s)
                del students[sid]
                print('Student removed.')
            elif choice == '3':
                room = read_text('Room number: ')
                if room in classrooms:
                    raise ValueError('Room already exists.')
                course = read_text('Course name: ')
                instructor = read_text('Instructor: ')
                capacity = int(input('Capacity: '))
                classrooms[room] = Classroom(room, course, instructor, capacity)
                print('Classroom created.')
            elif choice == '4':
                c = classrooms[input('Room number: ')]
                s = students[input('Student ID: ')]
                c.add_student(s)
                print('Student enrolled.')
            elif choice == '5':
                for s in students.values():
                    print(s)
            elif choice == '6':
                for c in classrooms.values():
                    print(c)
            elif choice == '7':
                classrooms[input('Room number: ')].display_students()
            elif choice == '8':
                save_data()
            elif choice == '9':
                save_data()
                print('Goodbye!')
                break
            elif choice == '10':
                c = classrooms[input('Room number: ')]
                c.remove_student(students[input('Student ID: ')])
                print('Enrollment removed.')
            elif choice == '11':
                s = students[input('Student ID: ')]
                major = read_text('New major: ')
                year = int(input('New academic year: '))
                s.set_year(year)
                s.set_major(major)
                print('Student updated.')
            elif choice == '12':
                c = classrooms[input('Room number: ')]
                c.set_capacity(int(input('New capacity: ')))
                print('Capacity updated.')
            else:
                print('Invalid menu choice.')
        except ValueError as error:
            print('Error:', error)
        except KeyError:
            print('Error: Student ID or room number not found.')
        except OSError as error:
            print('File error:', error)

if __name__ == "__main__":
    main()
