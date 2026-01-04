from abc import ABC, abstractmethod
from models import Student

import sqlite3
import json
import os


class StorageBackend(ABC):

    @abstractmethod
    def add(self, student): pass

    @abstractmethod
    def update(self, student_id, name=None, gpa=None): pass

    @abstractmethod
    def delete(self, student_id): pass

    @abstractmethod
    def list(self): pass

    @abstractmethod
    def search(self, keyword): pass

    @abstractmethod
    def best(self): pass

    @abstractmethod
    def worst(self): pass

    @abstractmethod
    def average_gpa(self): pass

class SQLiteStorage(StorageBackend):
    def __init__(self, db="students.db"):
        self.conn = sqlite3.connect(db)
        self.create_table()

    def create_table(self):
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            name TEXT,
            gpa REAL
        )
        """)

    def add(self, student):
        self.conn.execute(
            "INSERT OR REPLACE INTO students VALUES (?, ?, ?)",
            (student.student_id, student.name, student.gpa)
        )
        self.conn.commit()

    def update(self, student_id, name=None, gpa=None):
        if name:
            self.conn.execute(
                "UPDATE students SET name=? WHERE student_id=?",
                (name, student_id)
            )
        if gpa is not None:
            self.conn.execute(
                "UPDATE students SET gpa=? WHERE student_id=?",
                (gpa, student_id)
            )
        self.conn.commit()
        return True

    def delete(self, student_id):
        cur = self.conn.execute(
            "DELETE FROM students WHERE student_id=?",
            (student_id,)
        )
        self.conn.commit()
        return cur.rowcount > 0

    def list(self):
        cur = self.conn.execute(
            "SELECT student_id, name, gpa FROM students ORDER BY gpa DESC"
        )
        return [Student(*row) for row in cur]

    def search(self, keyword):
        cur = self.conn.execute(
            "SELECT student_id, name, gpa FROM students "
            "WHERE LOWER(name) LIKE ? OR student_id=?",
            (f"%{keyword.lower()}%", keyword)
        )
        return [Student(*row) for row in cur]

    def best(self):
        cur = self.conn.execute(
            "SELECT student_id, name, gpa FROM students ORDER BY gpa DESC LIMIT 1"
        )
        row = cur.fetchone()
        return Student(*row) if row else None

    def worst(self):
        cur = self.conn.execute(
            "SELECT student_id, name, gpa FROM students ORDER BY gpa ASC LIMIT 1"
        )
        row = cur.fetchone()
        return Student(*row) if row else None

    def average_gpa(self):
        cur = self.conn.execute("SELECT AVG(gpa) FROM students")
        return cur.fetchone()[0] or 0


class JSONStorage(StorageBackend):
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = {}
        self.load()

    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename) as f:
                for s in json.load(f):
                    student = Student.from_dict(s)
                    self.students[student.student_id] = student

    def save(self):
        with open(self.filename, "w") as f:
            json.dump(
                [s.to_dict() for s in self.students.values()],
                f,
                indent=4
            )

    def add(self, student):
        self.students[student.student_id] = student
        self.save()

    def update(self, student_id, name=None, gpa=None):
        s = self.students.get(student_id)
        if not s:
            return False
        if name:
            s.name = name
        if gpa is not None:
            s.gpa = gpa
        self.save()
        return True

    def delete(self, student_id):
        return self.students.pop(student_id, None) is not None

    def list(self):
        return sorted(self.students.values(), key=lambda s: s.gpa, reverse=True)

    def search(self, keyword):
        k = keyword.lower()
        return [s for s in self.students.values()
                if k in s.name.lower() or k == s.student_id.lower()]

    def best(self):
        return max(self.students.values(), key=lambda s: s.gpa, default=None)

    def worst(self):
        return min(self.students.values(), key=lambda s: s.gpa, default=None)

    def average_gpa(self):
        if not self.students:
            return 0
        return sum(s.gpa for s in self.students.values()) / len(self.students)
