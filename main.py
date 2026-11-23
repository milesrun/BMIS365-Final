# Grizzly Music Studio - lesson tracker

import matplotlib.pyplot as plt
import csv
from datetime import datetime, timedelta
from pathlib import Path

# CSV files live in the same folder as this script, no matter where it is run from
FOLDER = Path(__file__).parent
STUDENTS_FILE = FOLDER / "students.csv"
LESSONS_FILE = FOLDER / "lessons.csv"
WEEKLY_GOAL = 800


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
            datetime.strptime(text, "%Y-%m-%d")
            return text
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
        instrument = get_option("Instrument (piano/guitar): ", ["piano", "guitar"])
        students[name] = {"instrument": instrument, "level": level, "rate": rate}
        print(f"Added {name}.")


# Records a completed or cancelled lesson; completed lessons are paid at the student's rate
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

    lessons.append({"date": date, "student": name, "status": status, "paid": paid})
    print(f"Recorded {status} lesson for {name} on {date} (${paid:.2f}).")


# Returns the Monday of the week a date falls in, as text like "2026-11-16"
def week_start(date_text):
    day = datetime.strptime(date_text, "%Y-%m-%d")
    monday = day - timedelta(days=day.weekday())
    return monday.strftime("%Y-%m-%d")


# Adds up income for each instrument, using each student's instrument
def income_by_instrument(students, lessons):
    totals = {}
    for lesson in lessons:
        instrument = students.get(lesson["student"], {}).get("instrument", "unknown")
        totals[instrument] = totals.get(instrument, 0) + lesson["paid"]
    return totals


# Adds up income for each week, sorted from earliest week to latest
def income_by_week(lessons):
    totals = {}
    for lesson in lessons:
        week = week_start(lesson["date"])
        totals[week] = totals.get(week, 0) + lesson["paid"]
    return dict(sorted(totals.items()))


# Prints a summary of all lessons: income, cancellations, top instrument, and group totals
def show_report(students, lessons):
    if not lessons:
        print("No lessons recorded yet. Use option 4 to record one.")
        return

    completed = 0
    total_income = 0
    for lesson in lessons:
        if lesson["status"] == "completed":
            completed += 1
        total_income += lesson["paid"]

    cancelled = len(lessons) - completed
    cancel_rate = cancelled / len(lessons) * 100
    average = total_income / completed if completed > 0 else 0

    by_instrument = income_by_instrument(students, lessons)
    by_week = income_by_week(lessons)
    # max() with key= picks the instrument with the highest total
    top_instrument = max(by_instrument, key=by_instrument.get)

    print("\n--- Lesson Report ---")
    print(f"Lessons recorded:       {len(lessons)}")
    print(f"Completed / cancelled:  {completed} / {cancelled}")
    print(f"Cancellation rate:      {cancel_rate:.1f}%")
    print(f"Total income:           ${total_income:.2f}")
    print(f"Average per lesson:     ${average:.2f}")
    print(f"Top-earning instrument: {top_instrument} (${by_instrument[top_instrument]:.2f})")

    print("\nIncome by instrument:")
    for instrument, amount in by_instrument.items():
        print(f"  {instrument}: ${amount:.2f}")

    print(f"\nIncome by week (goal ${WEEKLY_GOAL}):")
    for week, amount in by_week.items():
        status = "goal met" if amount >= WEEKLY_GOAL else "below goal"
        print(f"  Week of {week}: ${amount:.2f} ({status})")

# Draws two charts and saves them as .png files in the project folder
def make_charts(students, lessons):
    if not lessons:
        print("No lessons recorded yet. Use option 4 to record one.")
        return

    # Bar chart: which instrument brings in the most money
    by_instrument = income_by_instrument(students, lessons)
    plt.figure()
    plt.bar(list(by_instrument.keys()), list(by_instrument.values()))
    plt.title("Income by Instrument")
    plt.xlabel("Instrument")
    plt.ylabel("Income ($)")
    plt.tight_layout()
    plt.savefig(FOLDER / "income_by_instrument.png")
    plt.close()

    # Line chart: weekly income compared with the weekly goal
    by_week = income_by_week(lessons)
    plt.figure()
    plt.plot(list(by_week.keys()), list(by_week.values()), marker="o", label="Income")
    plt.axhline(WEEKLY_GOAL, color="red", linestyle="--", label=f"${WEEKLY_GOAL} goal")
    plt.title("Income by Week")
    plt.xlabel("Week starting")
    plt.ylabel("Income ($)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(FOLDER / "income_by_week.png")
    plt.close()

    print("Saved income_by_instrument.png and income_by_week.png")

# Prints every option in the main menu
def show_menu():
    print("\n=== Grizzly Music Studio ===")
    print("1. View students")
    print("2. Add or update a student")
    print("3. Book a lesson")
    print("4. Record a lesson")
    print("5. Lesson report")
    print("6. Charts")
    print("7. Run 52-week simulation")
    print("8. Save and exit")


# Loads the data, runs the menu until the user exits, then saves both files
def main():
    students = load_students()
    lessons = load_lessons()

    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            save_students(students)
            save_lessons(lessons)
            print("Data saved. Goodbye!")
            break
        elif choice == "1":
            view_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "4":
            record_lesson(students, lessons)
        elif choice == "5":
            show_report(students, lessons)
        elif choice == "6":
            make_charts(students, lessons)
        elif choice in ["3", "7"]:
            print("Coming soon")            
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


main()