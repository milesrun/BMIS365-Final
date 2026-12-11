# Grizzly Music Studio

## Business Problem
Grizzly Music Studio is a small studio where one teacher gives private piano, guitar, drums, bass, and trumpet lessons to about 50 students. The teacher tracks students, lessons, and payments on paper and loses money when students cancel at the last minute. This app keeps students and lessons in one place.

## Business Question
How many lessons should I book each week so I still reach my $2,000 weekly income goal when some students cancel?

## How to Run
1. Open the project folder in VS Code
2. Run `main.py`
3. Choose an option from the menu

## Menu Options
1. View students
2. Add or update a student
3. Book a lesson
4. Record a lesson
5. Lesson report
6. Charts
7. Run booking simulation
8. Save and exit

## Files
- `main.py` - runs the menu (run this file)
- `studio.py` - loads, saves, views, adds, books, and records student and lesson data
- `reports.py` - group totals, the lesson report, and charts
- `students.csv` - student data (instrument, level, rate)
- `lessons.csv` - lessons that have been booked or recorded
- `income_by_instrument.png` - bar chart of income by instrument
- `income_by_week.png` - line chart of weekly income vs. the $2,000 goal
- `simulation.py` - simulates weeks of lessons to test booking levels
- `simulation_results.png` - bar chart of how often each booking level meets the goal

## Charts
![Income by instrument](income_by_instrument.png)

Trumpet lessons brought in the most income ($1,675), just ahead of guitar and bass ($1,625 each). Piano ($1,460) and drums ($1,395) brought in the least.

![Income by week](income_by_week.png)

Two of the four weeks met the $2,000 goal and two fell short, so the studio needs to book more lessons to reach the goal consistently.

## Simulation
**Question:** How many lessons should I book each week to reach my $2,000 weekly income goal when some students cancel?

**How it works:** Each booked lesson has a 15% chance of being cancelled. Lessons that happen pay $30, $35, or $40, chosen at random to match the studio's mix of students (50% beginner, 30% intermediate, 20% advanced). I simulated 1,000 weeks each for 65, 70, 75, 80, and 85 booked lessons and counted how often each week reached $2,000.

![Simulation results](simulation_results.png)

**Recommendation:** Book 75 lessons a week. That reaches the $2,000 goal in about 90% of weeks. Booking 70 averages about $2,000 but misses the goal in about half of weeks, so it is not enough to count on.

**Assumption:** Every student cancels at the same 15% rate and beginner, intermediate, and advanced students book lessons equally often. In real life some students cancel much more often than others, and cancellations may rise around holidays.

## Author
Miles Rundle