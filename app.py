print("================================")
print(" HABIT & PRODUCTIVITY ANALYTICS")
print("================================")

habits_recorded = 0
goals_met = 0
total_minutes = 0

while True:
    habit_name = input("\nEnter a habit (or type 'done' to finish): ")

    if habit_name.lower() == "done":
        break
    if habit_name.strip() == "":
        print("Habit name cannot be empty.")
        continue

    goal_text = input("Daily goal in minutes: ")
    while not goal_text.isdigit():
        print("Please enter a whole number, like 30.")
        goal_text = input("Daily goal in minutes: ")
    goal_minutes = int(goal_text)

    time_text = input("Minutes spent today: ")
    while not time_text.isdigit():
        print("Please enter a whole number, like 30.")
        time_text = input("Minutes spent today: ")
    time_spent = int(time_text)

    habits_recorded += 1
    total_minutes += time_spent

    if time_spent >= goal_minutes:
        goals_met += 1
        print(habit_name, "- goal completed!")
    else:
        print(habit_name, "- short by", goal_minutes - time_spent, "minutes")

print("\n===== TODAY'S SUMMARY =====")
print("Habits recorded:", habits_recorded)
print("Total minutes:", total_minutes)

if habits_recorded > 0:
    completion_rate = goals_met / habits_recorded * 100
    print("Goals met:", goals_met, "of", habits_recorded)
    print("Completion rate:", round(completion_rate, 1), "%")
else:
    print("No habits were recorded.")