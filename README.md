# University Classroom Management System

## Project Description

The University Classroom Management System is a Python application that manages student records, classrooms, and student enrollment. It uses object-oriented programming (OOP) to connect Student and Classroom objects. The system prevents duplicate enrollment, checks classroom capacity, and saves records in text files so they can be loaded again when the program restarts.

## Features

- Add, remove, and update student records.
- Create classrooms and update their capacity.
- Enroll students and remove enrollments.
- View students, classrooms, enrollment counts, and available seats.
- Validate input and handle exceptions.
- Load and save records using text files.
- Optional graphical user interface (GUI) using Tkinter.

## Project Structure

| File              | Purpose                                                                                           |
|-------------------|---------------------------------------------------------------------------------------------------|
| `student.py`      | Defines the Student class, attributes, getters, and setters.                                      |
| `classroom.py`    | Defines the Classroom class and manages enrollment and capacity.                                  |
| `main.py`         | Imports the classes, manages dictionaries and the console menu, and handles files and exceptions. |
| `gui.py`          | Optional Tkinter interface that reuses the original classes and file functions.                   |
| `students.txt`    | Stores student records.                                                                           |
| `classrooms.txt`  | Stores classroom records.                                                                         |
| `enrollments.txt` | Stores relationships between classrooms and students.                                             |
| `README.md`       | Project documentation.                                                                            |

## How to Run

1.  Install Python 3 from [python.org](https://www.python.org/downloads/).
2.  Download or clone this repository and open a terminal in the project folder.
3.  Keep the Python files and three text files together in the same folder.
4.  Run the console application:

``` bash
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable. You can also open `main.py` in IDLE and select **Run \> Run Module**.

### Optional GUI

If `gui.py` is included, run:

``` bash
python3 gui.py
```

The GUI requires Tkinter and a graphical desktop. Check Tkinter availability with `python3 -m tkinter`. The console version uses only Python's standard library. No third-party packages are required.

## Example Input and Output

The following excerpts are from a real console test using the supplied sample data. Repeated menus are omitted for readability.

### 1. Attempt enrollment in a full classroom

``` text
Enter your choice: 4
Room number: 102
Student ID: 1003
Error: Classroom is full.
```

### 2. Update capacity and enroll the student

``` text
Enter your choice: 12
Room number: 102
New capacity: 3
Capacity updated.

Enter your choice: 4
Room number: 102
Student ID: 1003
Student enrolled.
```

### 3. Display classroom enrollment

``` text
Enter your choice: 7
Room number: 102
102 - Database Fundamentals | Alex Morgan | 3/3 enrolled
Available seats: 0
1001 - John Smith, Information Technology, Year 2
1002 - Sarah Brown, Computer Science, Year 3
1003 - Michael Davis, Business, Year 1
```

### 4. Save and exit

``` text
Enter your choice: 9
Information saved.
Goodbye!
```

The saved `enrollments.txt` file contains:

``` text
101|1001
101|1002
101|1003
102|1001
102|1002
102|1003
```

## Python Concepts Used

| Concept                | Application                                                                                                            |
|------------------------|------------------------------------------------------------------------------------------------------------------------|
| Classes and objects    | Student and Classroom objects represent university records.                                                            |
| Instance attributes    | Store student names, majors, academic years, classroom capacity, and other information.                                |
| Instance methods       | `add_student()`, `remove_student()`, and `available_seats()` manage enrollment.                                        |
| Magic methods          | `__init__()` initializes objects, `__str__()` displays readable information, and `__len__()` counts enrolled students. |
| Getters and setters    | Retrieve and update information, with validation for academic year and capacity.                                       |
| Modules                | Separate classes and the main program into different Python files.                                                     |
| Dictionaries and lists | Dictionaries map unique IDs to objects; lists store enrolled Student objects.                                          |
| File handling          | `load_data()` reads records and `save_data()` writes records.                                                          |
| Exception handling     | `try`, `except`, and `raise` handle invalid operations and file errors.                                                |
| Loops and conditionals | Keep the console menu running and execute selected operations.                                                         |

## How the Classes Interact

The main program retrieves a Student object and a Classroom object from their dictionaries and calls the Classroom instance method:

``` python
c = classrooms[input('Room number: ')]
s = students[input('Student ID: ')]
c.add_student(s)
```

The Classroom object checks for duplicate enrollment and available capacity before adding the Student object to its list.

## File Handling and Exceptions

The program loads students and classrooms before loading enrollments. Records use the pipe character (`|`) as a field separator. Console options 8 and 9 save records; the GUI provides Save and Save and exit buttons. Saving replaces the existing text file contents, so keep backups when testing.

The program handles `ValueError` for invalid values or operations, `KeyError` for missing dictionary keys, and `OSError` for file access problems.

## Presentation Slides

**Presentation:** [ITS 211 Final Presentation](ITS_211_Final_Presentation.pptx)

Upload the PowerPoint file to the repository root with this exact filename for the link to work.

## Future Improvements

- Integrate a database instead of text files.
- Add student login and authentication.
- Support course schedules and attendance tracking.
- Improve the graphical user interface.

## Conclusion

This project demonstrates how Python classes, objects, methods, dictionaries, file handling, and exception handling can work together to solve a university management problem. It was developed as the final project for ITS 211.
