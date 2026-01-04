import json
import os
import sqlite3


class Student:
    def __init__(self, student_id, name, gpa):
        self.student_id = student_id
        self.name = name
        self.gpa = gpa



    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "gpa": self.gpa
        }
    
    def validate_gpa(self):
        if not 0.0 <= self.gpa <= 20.0:
            raise ValueError("GPA must be between 0.0 and 20.0")
        return round(self.gpa, 2)

    @staticmethod
    def from_dict(data):
        return Student(data["student_id"], data["name"], data["gpa"])


class StudentManager:
    def __init__(self, storage):
        """
        storage must implement the StorageBackend interface
        (SQLiteStorage or JSONStorage)
        """
        self.storage = storage

    # CRUD
    def add(self, student):
        self.storage.add(student)

    def update(self, student_id, name=None, gpa=None):
        return self.storage.update(student_id, name, gpa)

    def delete(self, student_id):
        return self.storage.delete(student_id)

    # Queries
    def list(self):
        return self.storage.list()

    def search(self, keyword):
        return self.storage.search(keyword)

    def best(self):
        return self.storage.best()

    def worst(self):
        return self.storage.worst()

    def average_gpa(self):
        return self.storage.average_gpa()
