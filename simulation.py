# Grizzly Music Studio - simulation
# Simulates weeks of lessons to answer the business question:
# "How many lessons should I book each week to reach my $800 goal when some students cancel?"

import random

# ---------- Settings ----------
WEEKLY_GOAL = 800                        # weekly income goal in dollars
CANCEL_CHANCE = 0.15                     # chance any one lesson gets cancelled (15%)
LESSON_RATES = [30, 35, 40]              # beginner, intermediate, and advanced rates
BOOKING_OPTIONS = [24, 26, 28, 30, 32]   # lessons booked per week to test
GOOD_ENOUGH = 80                         # % of weeks that must reach the goal
TRIALS = 1000                            # number of weeks to simulate for each option


# Simulates one week: each booked lesson is either cancelled or paid at a random rate.
# Returns the total income for that week.
def simulate_week(lessons_booked):
    income = 0
    for lesson in range(lessons_booked):
        if random.random() >= CANCEL_CHANCE:
            income += random.choice(LESSON_RATES)
    return income