# Grizzly Music Studio - data: load, save, view, add, and record lessons

import csv
from datetime import datetime
from pathlib import Path

# CSV files live in the same folder as this script, no matter where it is run from
FOLDER = Path(__file__).parent
STUDENTS_FILE = FOLDER / "students.csv"
LESSONS_FILE = FOLDER / "lessons.csv"

# Instruments the studio teaches; add to this list to offer more
INSTRUMENTS = ["piano", "guitar", "drums", "bass", "trumpet"]


# Reads students.csv into a dictionary; rates are converted from text to numbers
def load_students():
    students = {}
    try:
        with open(STUDENTS_FILE, newline="") as file:
            for row in csv.DictReader(file):
                students[row["name"]] = {
                    "instrument": row["instrument"],
                    "level": row["level"],
                    "rate": float(row["rate"]),
                }
    except FileNotFoundError:
        print("students.csv not found. Starting with no students.")
    return students


# Writes the students dictionary back to students.csv
def save_students(students):
    with open(STUDENTS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "instrument", "level", "rate"])
        for name, info in students.items():
            writer.writerow([name, info["instrument"], info["level"], f"{info['rate']:.2f}"])


# Reads lessons.csv into a list of dictionaries; the amount paid is converted to a number
def load_lessons():
    lessons = []
    try:
        with open(LESSONS_FILE, newline="") as file:
            for row in csv.DictReader(file):
                lessons.append({
                    "date": row["date"],
                    "student": row["student"],
                    "status": row["status"],
                    "paid": float(row["paid"]),
                })
    except FileNotFoundError:
        pass  # no lessons recorded yet; the file is created on first save
    return lessons


# Writes the lessons list back to lessons.csv
def save_lessons(lessons):
    with open(LESSONS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "student", "status", "paid"])
        for lesson in lessons:
            writer.writerow([lesson["date"], lesson["student"],
                             lesson["status"], f"{lesson['paid']:.2f}"])


# Prints every student with their instrument, level, and lesson rate
def view_students(students):
    if not students:
        print("No students yet.")
        return
    print("\n--- Students ---")
    for name, info in students.items():
        print(f"{name}: {info['instrument']}, {info['level']}, ${info['rate']:.2f}/lesson")


# Asks for a lesson rate and keeps asking until the user types a valid positive number
def get_rate():
    while True:
        text = input("Lesson rate ($): ").strip()
        try:
            rate = float(text)
            if rate > 0:
                return rate
            print("Rate must be greater than 0.")
        except ValueError:
            print("Please enter a number, like 30 or 32.50.")


# Keeps asking until the user types one of the allowed options
def get_option(prompt, options):
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print("Please type one of: " + ", ".join(options))


# Asks for a date and keeps asking until it is a real date in YYYY-MM-DD format
def get_date():
    while True:
        text = input("Lesson date (YYYY-MM-DD): ").strip()
        try:
            # strftime adds missing zeros, so 2026-1-5 is saved as 2026-01-05
            return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Please enter a real date, like 2026-11-15.")


# Adds a new student, or updates the level and rate if the student already exists
def add_student(students):
    name = input("Student name: ").strip().title()
    if name == "":
        print("Name cannot be blank.")
        return

    level = get_option("Level (beginner/intermediate/advanced): ",
                       ["beginner", "intermediate", "advanced"])
    rate = get_rate()

    if name in students:
        students[name]["level"] = level
        students[name]["rate"] = rate
        print(f"Updated {name}.")
    else:
        instrument = get_option(f"Instrument ({'/'.join(INSTRUMENTS)}): ", INSTRUMENTS)
        students[name] = {"instrument": instrument, "level": level, "rate": rate}
        print(f"Added {name}.")


# Returns the student's booked lesson on a date, or None if there isn't one
def find_booking(lessons, name, date):
    for lesson in lessons:
        if (lesson["student"] == name and lesson["date"] == date
                and lesson["status"] == "booked"):
            return lesson
    return None


# Books a future lesson; it is not paid until it is recorded as completed with option 4
def book_lesson(students, lessons):
    name = input("Student name: ").strip().title()
    if name == "":
        print("Name cannot be blank.")
        return
    if name not in students:
        print(f"{name} is not a student. Add them with option 2 first.")
        return

    date = get_date()
    if date < datetime.now().strftime("%Y-%m-%d"):
        print("That date has passed. Use option 4 to record a past lesson.")
        return
    if find_booking(lessons, name, date):
        print(f"{name} already has a lesson booked on {date}.")
        return

    lessons.append({"date": date, "student": name, "status": "booked", "paid": 0.00})
    print(f"Booked a lesson for {name} on {date}.")


# Prints every booked lesson that has not been recorded yet, earliest first
def view_bookings(lessons):
    booked = [lesson for lesson in lessons if lesson["status"] == "booked"]
    print("\nBooked lessons:")
    if not booked:
        print("  None")
    for lesson in sorted(booked, key=lambda lesson: lesson["date"]):
        print(f"  {lesson['date']}: {lesson['student']}")


# Records a completed or cancelled lesson, updating the booking if there is one; completed lessons are paid at the student's rate
def record_lesson(students, lessons):
    name = input("Student name: ").strip().title()
    if name == "":
        print("Name cannot be blank.")
        return
    if name not in students:
        print(f"{name} is not a student. Add them with option 2 first.")
        return

    date = get_date()
    status = get_option("Status (completed/cancelled): ", ["completed", "cancelled"])
    if status == "completed":
        paid = students[name]["rate"]
    else:
        paid = 0.00

    booking = find_booking(lessons, name, date)
    if booking:
        booking["status"] = status
        booking["paid"] = paid
    else:
        lessons.append({"date": date, "student": name, "status": status, "paid": paid})
    print(f"Recorded {status} lesson for {name} on {date} (${paid:.2f}).")