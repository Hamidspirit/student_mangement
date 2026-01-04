import subprocess
import sys
import os
import json

CLI = [sys.executable, "main.py"]

ADMIN_LOGIN = "admin\nadmin123\n"
STUDENT_LOGIN = "student\nstudent123\n"


def run(cmd, input_data=""):
    print(f"\n▶ Running: {' '.join(cmd)}")
    result = subprocess.run(
        cmd,
        input=input_data,
        text=True,
        capture_output=True
    )
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    return result.stdout


def test_admin_crud():
    print("\n=== ADMIN CRUD TEST ===")

    run(CLI + ["add", "S001", "Alice", "3.8"], ADMIN_LOGIN)
    run(CLI + ["add", "S002", "Bob", "2.5"], ADMIN_LOGIN)
    run(CLI + ["add", "S003", "Charlie", "3.2"], ADMIN_LOGIN)

    run(CLI + ["list"], ADMIN_LOGIN)

    run(CLI + ["update", "S002", "--gpa", "3.0"], ADMIN_LOGIN)
    run(CLI + ["delete", "S003"], ADMIN_LOGIN)

    run(CLI + ["list"], ADMIN_LOGIN)


def test_search_and_stats():
    print("\n=== SEARCH & STATS TEST ===")

    run(CLI + ["search", "Alice"], ADMIN_LOGIN)
    run(CLI + ["best"], ADMIN_LOGIN)
    run(CLI + ["worst"], ADMIN_LOGIN)
    run(CLI + ["average"], ADMIN_LOGIN)


def test_validation():
    print("\n=== GPA VALIDATION TEST ===")

    run(CLI + ["add", "S009", "InvalidGPA", "6.0"], ADMIN_LOGIN)


def test_permissions():
    print("\n=== PERMISSION TEST (STUDENT ROLE) ===")

    run(CLI + ["list"], STUDENT_LOGIN)
    run(CLI + ["best"], STUDENT_LOGIN)

    # These should FAIL
    run(CLI + ["add", "S010", "Hacker", "4.0"], STUDENT_LOGIN)
    run(CLI + ["delete", "S001"], STUDENT_LOGIN)


def test_export():
    print("\n=== EXPORT TEST ===")

    run(CLI + ["export", "--json", "test_students.json"], ADMIN_LOGIN)
    run(CLI + ["export", "--csv", "test_students.csv"], ADMIN_LOGIN)

    assert os.path.exists("test_students.json"), "JSON export failed"
    assert os.path.exists("test_students.csv"), "CSV export failed"

    with open("test_students.json") as f:
        data = json.load(f)
        assert len(data) > 0, "Exported JSON is empty"

    print("Export files verified ✔")


def test_interactive_smoke():
    print("\n=== INTERACTIVE MODE SMOKE TEST ===")
    run(CLI + ["interactive"], ADMIN_LOGIN + "6\n")


def cleanup():
    print("\n=== CLEANUP ===")
    for f in ["test_students.json", "test_students.csv"]:
        if os.path.exists(f):
            os.remove(f)
    print("Cleanup done.")


if __name__ == "__main__":
    print("\n🧪 STARTING FULL CLI TEST SUITE")

    test_admin_crud()
    test_search_and_stats()
    test_validation()
    test_permissions()
    test_export()
    test_interactive_smoke()
    cleanup()

    print("\n✅ ALL TESTS COMPLETED")
