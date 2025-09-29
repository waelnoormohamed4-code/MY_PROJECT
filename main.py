import sqlite3


conn = sqlite3.connect('students.db')
cursor = conn.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    grade INTEGER,
    status TEXT
)
''')
conn.commit()


def show_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)


def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()


def add_student(name, grade, status):
    cursor.execute("INSERT INTO students (name, grade, status) VALUES (?, ?, ?)", 
                   (name, grade, status))
    conn.commit()


def update_status(student_id, status):
    cursor.execute("UPDATE students SET status=? WHERE id=?", (status, student_id))
    conn.commit()


add_student("Alice", 85, "Pass")
add_student("Bob", 70, "Pass")
add_student("Charlie", 40, "Fail")
add_student("David", 60, "Pass")

print("All students:")
show_students()


delete_student(2)
delete_student(3)


add_student("Eve", 90, "Pass")
add_student("Frank", 50, "Fail")
add_student("Grace", 75, "Pass")


update_status(1, "Pass")  
update_status(4, "Fail")  

print("\nUpdated students:")
show_students()


conn.close()