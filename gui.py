# ITS 211 Final Project - optional graphical interface
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from main import students, classrooms, load_data, save_data
from student import Student
from classroom import Classroom

# The original classes and file functions are reused.
def ask(label):
    value = simpledialog.askstring('Classroom Management', label, parent=root)
    if value is None:
        raise InterruptedError()
    value = value.strip()
    if not value or '|' in value or '\n' in value:
        raise ValueError('Enter a nonempty value without the | character.')
    return value

def refresh():
    for table in (student_table, room_table, enrollment_table):
        for item in table.get_children():
            table.delete(item)
    for sid, s in students.items():
        student_table.insert('', 'end', iid=sid, values=(sid, s.get_name(), s.get_major(), s.get_year()))
    for room, c in classrooms.items():
        room_table.insert('', 'end', iid=room, values=(room, c.course_name, c.instructor, c.capacity, len(c), c.available_seats()))
        for s in c.students:
            enrollment_table.insert('', 'end', values=(room, c.course_name, s.get_student_id(), s.get_name()))
    status.set(f'{len(students)} students   |   {len(classrooms)} classrooms   |   {sum(len(c) for c in classrooms.values())} enrollments')

def selected(table, prompt):
    items = table.selection()
    return items[0] if items else ask(prompt)

def action(choice):
    try:
        if choice == 'Add student':
            sid = ask('Student ID')
            if sid in students:
                raise ValueError('Student ID already exists.')
            students[sid] = Student(sid, ask('Name'), ask('Major'), int(ask('Academic year (1-4)')))
        elif choice == 'Remove student':
            sid = selected(student_table, 'Student ID')
            s = students[sid]
            if not messagebox.askyesno('Confirm', 'Remove student and all enrollments?', parent=root):
                return
            for c in classrooms.values():
                if s in c.students:
                    c.remove_student(s)
            del students[sid]
        elif choice == 'Update student':
            s = students[selected(student_table, 'Student ID')]
            major = ask('New major')
            year = int(ask('New academic year'))
            s.set_year(year)
            s.set_major(major)
        elif choice == 'Create classroom':
            room = ask('Room number')
            if room in classrooms:
                raise ValueError('Room already exists.')
            classrooms[room] = Classroom(room, ask('Course name'), ask('Instructor'), int(ask('Capacity')))
        elif choice == 'Update capacity':
            c = classrooms[selected(room_table, 'Room number')]
            c.set_capacity(int(ask('New capacity')))
        elif choice in ('Enroll student', 'Remove enrollment'):
            c = classrooms[ask('Room number')]
            s = students[ask('Student ID')]
            if choice == 'Enroll student':
                c.add_student(s)
            else:
                c.remove_student(s)
        elif choice == 'Save':
            save_data()
        elif choice == 'Save and exit':
            save_data()
            root.destroy()
            return
        refresh()
        messagebox.showinfo('Success', choice + ': completed.', parent=root)
    except InterruptedError:
        return
    except KeyError:
        messagebox.showerror('Error', 'Student ID or room number not found.', parent=root)
    except (ValueError, OSError) as error:
        messagebox.showerror('Error', str(error), parent=root)

def make_table(parent, columns, widths):
    frame = ttk.Frame(parent, padding=12)
    frame.pack(fill='both', expand=True)
    table = ttk.Treeview(frame, columns=columns, show='headings', selectmode='browse')
    for col, width in zip(columns, widths):
        table.heading(col, text=col)
        table.column(col, width=width, minwidth=55)
    scroll = ttk.Scrollbar(frame, orient='vertical', command=table.yview)
    table.configure(yscrollcommand=scroll.set)
    scroll.pack(side='right', fill='y')
    table.pack(fill='both', expand=True)
    return table

def buttons(parent, choices):
    bar = ttk.Frame(parent, padding=10)
    bar.pack(fill='x')
    for choice in choices:
        ttk.Button(bar, text=choice, command=lambda c=choice: action(c)).pack(side='left', padx=4)

def run():
    global root, status, student_table, room_table, enrollment_table
    root = tk.Tk()
    root.title('University Classroom Management')
    root.geometry('1000x620')
    root.minsize(760, 420)
    try:
        load_data()
    except (OSError, ValueError, KeyError) as error:
        messagebox.showerror('Cannot load data', str(error), parent=root)
        root.destroy()
        return
    ttk.Label(root, text='University Classroom Management', font=('Arial', 22, 'bold')).pack(anchor='w', padx=20, pady=(20, 5))
    status = tk.StringVar()
    ttk.Label(root, textvariable=status).pack(anchor='w', padx=20, pady=(0, 12))
    tabs = ttk.Notebook(root)
    tabs.pack(fill='both', expand=True, padx=16, pady=8)
    a, b, c = ttk.Frame(tabs), ttk.Frame(tabs), ttk.Frame(tabs)
    tabs.add(a, text='Students')
    tabs.add(b, text='Classrooms')
    tabs.add(c, text='Enrollments')
    buttons(a, ['Add student', 'Update student', 'Remove student'])
    student_table = make_table(a, ('ID', 'Name', 'Major', 'Year'), (100, 230, 280, 70))
    buttons(b, ['Create classroom', 'Update capacity'])
    room_table = make_table(b, ('Room', 'Course', 'Instructor', 'Capacity', 'Enrolled', 'Available'), (75, 210, 180, 80, 80, 80))
    buttons(c, ['Enroll student', 'Remove enrollment'])
    enrollment_table = make_table(c, ('Room', 'Course', 'Student ID', 'Name'), (80, 230, 110, 220))
    buttons(root, ['Save', 'Save and exit'])
    root.protocol('WM_DELETE_WINDOW', lambda: action('Save and exit'))
    refresh()
    root.mainloop()

if __name__ == '__main__':
    run()
