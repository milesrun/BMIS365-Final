# Grizzly Music Studio - reports: group totals, text report, and charts

from datetime import datetime, timedelta
from pathlib import Path

import matplotlib.pyplot as plt

import studio

# Charts are saved in the same folder as this script
FOLDER = Path(__file__).parent
WEEKLY_GOAL = 2000


# Leaves out booked lessons, since they have not happened or been paid yet
def recorded_lessons(lessons):
    return [lesson for lesson in lessons if lesson["status"] != "booked"]


# Returns the Monday of the week a date falls in, as text like "2026-11-16"
def week_start(date_text):
    day = datetime.strptime(date_text, "%Y-%m-%d")
    monday = day - timedelta(days=day.weekday())
    return monday.strftime("%Y-%m-%d")


# Adds up income for each instrument, using each student's instrument.
# Every instrument starts at $0 so ones with no lessons yet still show up.
def income_by_instrument(students, lessons):
    totals = {instrument: 0 for instrument in studio.INSTRUMENTS}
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
    lessons = recorded_lessons(lessons)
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
    lessons = recorded_lessons(lessons)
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