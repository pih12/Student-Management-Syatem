import sqlite3
from student import Student

DB_NAME = 'students.db'

class Database:
    def __init__(self):
        """Initializes the SQLite database connection using OOP."""
        self.conn = sqlite3.connect(DB_NAME)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        """Creates the students table if it doesn't exist."""
        query = '''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            math REAL DEFAULT 0,
            science REAL DEFAULT 0,
            english REAL DEFAULT 0
        )
        '''
        self.cursor.execute(query)
        self.conn.commit()

    def add_student(self, student):
        """Adds a new student and their marks to the database."""
        query = 'INSERT INTO students (name, math, science, english) VALUES (?, ?, ?, ?)'
        self.cursor.execute(query, (student.name, student.math_mark, student.science_mark, student.english_mark))
        self.conn.commit()

    def get_all_students(self):
        """Fetches all students and converts them into Student OOP objects."""
        self.cursor.execute('SELECT * FROM students')
        rows = self.cursor.fetchall()
        # Convert DB rows back into Student instances
        return [Student(row[0], row[1], row[2], row[3], row[4]) for row in rows]

    def update_student(self, student_id, name, math, science, english):
        """Updates an existing student's data using their ID."""
        query = '''
        UPDATE students 
        SET name=?, math=?, science=?, english=? 
        WHERE id=?
        '''
        self.cursor.execute(query, (name, math, science, english, student_id))
        self.conn.commit()

    def delete_student(self, student_id):
        """Deletes a student from the database using their ID."""
        self.cursor.execute('DELETE FROM students WHERE id=?', (student_id,))
        self.conn.commit()

    def __del__(self):
        """Ensures the connection is closed when the object is destroyed."""
        self.conn.close()
