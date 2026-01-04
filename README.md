# Advanced student mangement system

This is a program that registers students, calculates average GPA, and gives you a list of the students based on 
their GPA.

A fully featured, production‑grade **command‑line student management system** built in Python.

This tool allows you to manage students, calculate GPAs, search records, export reports, and securely control access — all from the terminal.

It is designed with **clean architecture**, **pluggable storage backends**, and **graceful fallbacks**.

---

## Features

* Object‑oriented design
* CRUD operations (Create, Read, Update, Delete)
* GPA validation (0.0 – 4.0)
* Ordered student listing by GPA
* Best / worst student detection
* Average GPA calculation
* Search by name or student ID
* Export to **JSON** and **CSV**
* Interactive mode (menu‑driven)
* Role‑based authentication (Admin / Student)
* **SQLite database (primary)**
* **JSON file fallback** if database is unavailable
* Rich terminal output using tables and colors

---

## 🧠 How It Works (Architecture Overview)

The application is structured into clear layers:

```
CLI Interface
 └── Authentication Layer
     └── StudentManager
         └── Storage Backend
             ├── SQLite (primary)
             └── JSON (fallback)
```

### Storage Logic

* The system **attempts to use SQLite first**
* If SQLite fails to initialize, it **automatically falls back to JSON storage**
* Only **one backend is active at a time**
* The CLI and manager remain backend‑agnostic

This design ensures reliability, scalability, and easy testing.

---

## 🔐 Authentication & Roles

Users must log in before executing commands.

### Roles

| Role    | Permissions                     |
| ------- | ------------------------------- |
| Admin   | Full access (CRUD, export)      |
| Student | Read‑only (list, search, stats) |

Authentication is enforced **before** privileged commands run.

---

## 📦 Requirements

* Python 3.9+
* pip

### Dependencies

```
rich
```

Install dependencies:

```bash
pip install rich
```

or 

```bash
pip install -r requirements.txt
```

---

## Test Application

```bash
python test_cli.py
```

## 🚀 Running the Application

From the project root:

```bash
python main.py <command> [options]
```

---

## 🧾 Available Commands

### Add a Student (Admin only)

```bash
python main.py add S001 "Alice" 6.8
```

### Update a Student (Admin only)

```bash
python main.py update S001 --name "Alice Smith" --gpa 11.9
```

### Delete a Student (Admin only)

```bash
python main.py delete S001
```

### List Students

```bash
python main.py list
```

Students are shown **ordered by GPA** in a formatted table.

### Search

```bash
python main.py search Alice
```

Search works by **name substring** or **exact student ID**.

### Statistics

```bash
python main.py best
python main.py worst
python main.py average
```

### Export Reports (Admin only)

```bash
python main.py export --json report.json
python main.py export --csv report.csv
```

### Interactive Mode

```bash
python main.py interactive
```

A menu‑driven interface for users who prefer prompts over flags.

---

## 🧪 How to Test the System

### 1️⃣ Basic Flow Test

1. Start the CLI
2. Log in as admin
3. Add multiple students
4. List students
5. Check best / worst
6. Export results

### 2️⃣ Permission Test

1. Log in as student
2. Attempt:

   * add
   * update
   * delete
3. Confirm access is denied

### 3️⃣ GPA Validation Test

Try invalid values:

```bash
python main.py add S009 Test 155.0
```

Expected result: validation error

### 4️⃣ Fallback Test (Advanced)

1. Temporarily rename or lock the SQLite database file
2. Run the CLI
3. Observe fallback message
4. Confirm data is stored in JSON

---

## 🗂 Project Structure

```
student_cli/
│
├── utils.py           # some utility functions that this app needs
├── database.py        # database layer
├── models.py          # student and student manager class live here
├── main.py            # main program entry run this
├── cli.py
├── students.db        # SQLite database (auto‑created)
├── students.json      # JSON fallback storage
├── README.md
```

---

## 🔧 Configuration Notes

* SQLite is the default and preferred backend
* JSON is only used if SQLite fails
* Authentication credentials are currently hardcoded

---

## 🛠 Future Enhancements

* Password hashing
* User accounts stored in DB
* Automatic JSON → SQLite sync
* Backend selection flags
* Audit logging
* Unit tests & CI
* Text‑based UI (TUI)

---

## 📜 License

Educational / personal use. Extend freely.
