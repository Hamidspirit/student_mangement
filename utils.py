from models import Student
from database import SQLiteStorage, JSONStorage

USERS = {
    "admin": {"password": "admin123", "role": "admin"},
    "student": {"password": "student123", "role": "student"}
}

def login():
    username = input("Username: ")
    password = input("Password: ")

    user = USERS.get(username)
    if not user or user["password"] != password:
        raise PermissionError("Invalid credentials")

    return user["role"]


def validate_gpa(gpa):
    if not 0.0 <= gpa <= 20.0:
        raise ValueError("GPA must be between 0.0 and 20.0")
    return round(gpa, 2)

def get_storage():
    try:
        return SQLiteStorage(db="students.db")
    except Exception:
        print("⚠ Database unavailable. Using JSON fallback.")
        return JSONStorage(filename="students.json")

def interactive_mode(manager):
    while True:
        print("""
1. Add student
2. List students
3. Search
4. Best / Worst
5. Average GPA
6. Exit
""")
        choice = input("Select: ").strip()

        if choice == "1":
            sid = input("ID: ")
            name = input("Name: ")
            gpa = validate_gpa(float(input("GPA: ")))
            manager.add(Student(sid, name, gpa))

        elif choice == "2":
            for s in manager.list():
                print(s)

        elif choice == "3":
            key = input("Search: ")
            for s in manager.search(key):
                print(s)

        elif choice == "4":
            print("Best:", manager.best())
            print("Worst:", manager.worst())

        elif choice == "5":
            print("Average GPA:", manager.average_gpa())

        elif choice == "6":
            break
