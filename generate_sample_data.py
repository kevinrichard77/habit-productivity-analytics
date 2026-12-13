import csv
import os
import random
from datetime import date, timedelta

random.seed(42)

# habit name: (daily goal in minutes, chance of meeting the goal)
HABITS = {
    "Reading": (30, 0.75),
    "Exercise": (45, 0.55),
    "Coding practice": (60, 0.65),
}
DAYS = 60
OUTPUT_FILE = os.path.join("data", "sample_habits.csv")

os.makedirs("data", exist_ok=True)
start_day = date.today() - timedelta(days=DAYS - 1)

rows = []
for day_number in range(DAYS):
    day = start_day + timedelta(days=day_number)
    for habit, (goal, chance) in HABITS.items():
        if random.random() < chance:
            minutes = random.randint(goal, goal + 20)
        else:
            minutes = random.randint(0, goal - 5)
        rows.append([day.isoformat(), habit, goal, minutes])

with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "habit", "goal_minutes", "minutes_spent"])
    writer.writerows(rows)

print("Created", OUTPUT_FILE, "with", len(rows), "SAMPLE (fake) records.")