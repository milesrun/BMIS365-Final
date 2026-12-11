# Grizzly Music Studio - simulation
# Simulates weeks of lessons to answer the business question:
# "How many lessons should I book each week to reach my $2,000 goal when some students cancel?"

import random
from pathlib import Path

import matplotlib.pyplot as plt

# The chart is saved in the same folder as this script
FOLDER = Path(__file__).parent

# ---------- Settings ----------
WEEKLY_GOAL = 2000                       # weekly income goal in dollars
CANCEL_CHANCE = 0.15                     # chance any one lesson gets cancelled (15%)
# Rates match the student mix: 5 beginner, 3 intermediate, and 2 advanced out of every 10
LESSON_RATES = [30, 30, 30, 30, 30, 35, 35, 35, 40, 40]
BOOKING_OPTIONS = [65, 70, 75, 80, 85]   # lessons booked per week to test
GOOD_ENOUGH = 80                         # % of weeks that must reach the goal
TRIALS = 1000                            # number of weeks to simulate for each option


# Simulates one week: each booked lesson is either cancelled or paid at a random rate.
# Returns the total income for that week.
def simulate_week(lessons_booked):                  # takes the number of lessons booked that week, like 75
    income = 0                                      # start the week's total at $0
    for lesson in range(lessons_booked):            # repeat once for each booked lesson
        if random.random() >= CANCEL_CHANCE:        # random number from 0 to 1; below 0.15 means cancelled (pays $0)
            income += random.choice(LESSON_RATES)   # lesson happened: add a random rate ($30, $35, or $40)
    return income                                   # send back the week's total income


# Tests each booking level over many weeks, prints a results table, and recommends one
def run_simulation():
    print(f"\nSimulating {TRIALS} weeks for each booking level...")
    print("Booked   Avg income   Weeks meeting goal")

    percents = []
    for booked in BOOKING_OPTIONS:
        total = 0
        goal_weeks = 0
        for trial in range(TRIALS):
            income = simulate_week(booked)
            total += income
            if income >= WEEKLY_GOAL:
                goal_weeks += 1
        average = total / TRIALS
        percent = goal_weeks / TRIALS * 100
        percents.append(percent)
        print(f"  {booked}       ${average:.2f}      {percent:.1f}%")

    # Recommend the fewest lessons that reach the goal in enough weeks
    recommended = 0
    for i in range(len(BOOKING_OPTIONS)):
        if percents[i] >= GOOD_ENOUGH and recommended == 0:
            recommended = BOOKING_OPTIONS[i]

    if recommended == 0:
        print("\nNone of the options reached the goal often enough. Test higher booking levels.")
    else:
        print(f"\nRecommendation: book {recommended} lessons a week.")
        # Bar chart: how often each booking level reaches the goal
    plt.figure()
    plt.bar([str(b) for b in BOOKING_OPTIONS], percents)
    plt.axhline(GOOD_ENOUGH, color="red", linestyle="--", label=f"{GOOD_ENOUGH}% target")
    plt.title(f"Weeks Meeting the ${WEEKLY_GOAL} Goal")
    plt.xlabel("Lessons booked per week")
    plt.ylabel("Weeks meeting goal (%)")
    plt.ylim(0, 100)
    plt.legend()
    plt.tight_layout()
    plt.savefig(FOLDER / "simulation_results.png")
    plt.close()
    print("Saved simulation_results.png")