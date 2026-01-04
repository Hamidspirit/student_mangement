import argparse
import csv
import json
from rich.console import Console
from rich.table import Table


from models import StudentManager, Student
from utils import validate_gpa, interactive_mode, login, get_storage

console = Console()

ADMIN_COMMANDS = {"add", "update", "delete", "export"}

def main():
    parser = argparse.ArgumentParser(
        description="Advanced Student Management CLI"
    )
    sub = parser.add_subparsers(dest="command")

    # add
    add = sub.add_parser("add")
    add.add_argument("id")
    add.add_argument("name")
    add.add_argument("gpa", type=float)

    # update
    update = sub.add_parser("update")
    update.add_argument("id")
    update.add_argument("--name")
    update.add_argument("--gpa", type=float)

    # delete
    delete = sub.add_parser("delete")
    delete.add_argument("id")

    # list
    sub.add_parser("list")

    # search
    search = sub.add_parser("search")
    search.add_argument("keyword")

    # stats
    sub.add_parser("best")
    sub.add_parser("worst")
    sub.add_parser("average")

    # export
    export = sub.add_parser("export")
    export.add_argument("--csv")
    export.add_argument("--json")

    sub.add_parser("interactive")


    args = parser.parse_args()
    storage = get_storage()
    manager = StudentManager(storage)

    if not args.command:
        parser.print_help()
        return

    role = login()

    if args.command in ADMIN_COMMANDS and role != "admin":
        print("❌ Permission denied")
        return

    if args.command == "add":
        try:
            gpa = validate_gpa(args.gpa)
            manager.add(Student(args.id, args.name, gpa))
            print("Student added.")
        except ValueError as e:
            print(e)


    elif args.command == "update":
        try:
            gpa = validate_gpa(args.gpa)
            manager.update(args.id, args.name, gpa)
        except ValueError as e:
            print(f"ERROR: {e}")

    elif args.command == "delete":
        print("Deleted." if manager.delete(args.id) else "Student not found.")

    elif args.command == "list":
        table = Table(title="Students (Ordered by GPA)")

        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("GPA", justify="right", style="green")

        for s in manager.list():
            table.add_row(s.student_id, s.name, f"{s.gpa:.2f}")

        console.print(table)

    elif args.command == "search":
        for s in manager.search(args.keyword):
            print(s)

    elif args.command == "best":
        s = manager.best()
        if not s:
            console.print("No students found.", style="yellow")
        else:
            console.print(f"🏆 Best: {s.name} ({s.gpa:.2f})", style="bold green")

    elif args.command == "worst":
        s = manager.worst()
        if not s:
            console.print("No Student Found", style="yellow")
        else:
            console.print(f" Worst: {s.name} ({s.gpa:.2f})", style="bold red")

    elif args.command == "average":
        print(f"Average GPA: {manager.average_gpa():.2f}")

    elif args.command == "export":
        if args.json:
            with open(args.json, "w") as f:
                json.dump(
                    [s.to_dict() for s in manager.list()],
                    f,
                    indent=4
                )
            print("Exported JSON.")
        if args.csv:
            with open(args.csv, "w", newline="") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=["student_id", "name", "gpa"]
                )
                writer.writeheader()
                for s in manager.list():
                    writer.writerow(s.to_dict())
            print("Exported CSV.")

    elif args.command == "interactive":
        interactive_mode(manager)


    else:
        parser.print_help()


if __name__ == "__main__":
    main()
