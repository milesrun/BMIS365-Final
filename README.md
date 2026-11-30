# Grizzly Music Studio

## Business Problem
Grizzly Music Studio is a small studio where one teacher gives private piano and guitar lessons to about 20 students. The teacher tracks students, lessons, and payments on paper and loses money when students cancel at the last minute. This app keeps students and lessons in one place.

## Business Question
How many lessons should I book each week so I still reach my $800 weekly income goal when some students cancel?

## How to Run
1. Open the project folder in VS Code
2. Run `main.py`
3. Choose an option from the menu

## Menu Options
1. View students
2. Add or update a student
3. Book a lesson (coming soon)
4. Record a lesson
5. Lesson report
6. Charts
7. Run booking simulation
8. Save and exit

## Files
- `main.py` - runs the menu (run this file)
- `studio.py` - loads, saves, views, adds, and records student and lesson data
- `reports.py` - group totals, the lesson report, and charts
- `students.csv` - student data (instrument, level, rate)
- `lessons.csv` - lessons that have been recorded
- `income_by_instrument.png` - bar chart of income by instrument
- `income_by_week.png` - line chart of weekly income vs. the $800 goal
- `simulation.py` - simulates weeks of lessons to test booking levels
- `simulation_results.png` - bar chart of how often each booking level meets the goal

## Charts
![Income by instrument](income_by_instrument.png)

Guitar lessons brought in slightly more income than piano lessons ($1,625 vs. $1,460).

![Income by week](income_by_week.png)

Two of the four weeks met the $800 goal and two fell short, so the studio needs to book more lessons to reach the goal consistently.

## Simulation
**Question:** How many lessons should I book each week to reach my $800 weekly income goal when some students cancel?

**How it works:** Each booked lesson has a 15% chance of being cancelled. Lessons that happen pay a random rate of $30, $35, or $40. I simulated 1,000 weeks each for 24, 26, 28, 30, and 32 booked lessons and counted how often each week reached $800.

![Simulation results](simulation_results.png)

**Recommendation:** Book 30 lessons a week. That reaches the $800 goal in about 90% of weeks. Booking 28 averages over $800 but misses the goal almost 3 weeks out of 10, so the teacher could choose 28 to work fewer hours if missing the goal sometimes is acceptable.

**Assumption:** Every student cancels at the same 15% rate and all three lesson rates are equally common. In real life some students cancel much more often than others, and cancellations may rise around holidays.

## Author
Miles Rundle