import csv
import os
from datetime import date

DATA_FILE = os.path.join("data", "habits.csv")
FIELDS = ["date", "habit", "goal_minutes", "minutes_spent"]


def ask_whole_number(prompt):
    text = input(prompt)
    while not text.isdigit():
        print("Please enter a whole number, like 30.")
        text = input(prompt)
    return int(text)


def load_records():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, newline="") as file:
        return list(csv.DictReader(file))


def save_all_records(records):
    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def add_record():
    habit = input("Habit name: ").strip()
    if habit == "":
        print("Habit name cannot be empty.")
        return
    goal = ask_whole_number("Daily goal in minutes: ")
    minutes = ask_whole_number("Minutes spent today: ")

    records = load_records()
    records.append({
        "date": date.today().isoformat(),
        "habit": habit,
        "goal_minutes": goal,
        "minutes_spent": minutes,
    })
    save_all_records(records)

    if minutes >= goal:
        print(habit, "- goal completed!")
    else:
        print(habit, "- short by", goal - minutes, "minutes")


def show_history(records):
    if not records:
        print("No records yet.")
        return
    print(f"\n{'No.':<5}{'Date':<12}{'Habit':<20}{'Goal':<7}{'Spent':<7}")
    for number, record in enumerate(records, start=1):
        print(f"{number:<5}{record['date']:<12}{record['habit']:<20}"
              f"{record['goal_minutes']:<7}{record['minutes_spent']:<7}")


def choose_record(records):
    show_history(records)
    if not records:
        return None
    while True:
        number = ask_whole_number("Record number (0 to cancel): ")
        if number == 0:
            return None
        if number <= len(records):
            return number - 1
        print("No record with that number.")


def edit_record(records):
    index = choose_record(records)
    if index is None:
        return
    record = records[index]
    print("Press Enter to keep the current value.")

    new_habit = input(f"Habit [{record['habit']}]: ").strip()
    if new_habit != "":
        record["habit"] = new_habit

    new_goal = input(f"Goal minutes [{record['goal_minutes']}]: ").strip()
    if new_goal.isdigit():
        record["goal_minutes"] = int(new_goal)
    elif new_goal != "":
        print("Not a whole number, goal kept.")

    new_minutes = input(f"Minutes spent [{record['minutes_spent']}]: ").strip()
    if new_minutes.isdigit():
        record["minutes_spent"] = int(new_minutes)
    elif new_minutes != "":
        print("Not a whole number, minutes kept.")

    save_all_records(records)
    print("Record updated.")


def delete_record(records):
    index = choose_record(records)
    if index is None:
        return
    answer = input("Delete this record permanently? (y/n): ").strip().lower()
    if answer == "y":
        records.pop(index)
        save_all_records(records)
        print("Record deleted.")
    else:
        print("Nothing was deleted.")


def main():
    os.makedirs("data", exist_ok=True)

    print("================================")
    print(" HABIT & PRODUCTIVITY ANALYTICS")
    print("================================")

    while True:
        print("\n1. Log a habit")
        print("2. View history")
        print("3. Edit a record")
        print("4. Delete a record")
        print("5. Quit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            show_history(load_records())
        elif choice == "3":
            edit_record(load_records())
        elif choice == "4":
            delete_record(load_records())
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()