import pandas as pd

DATA_FILE = "data/sample_habits.csv"

df = pd.read_csv(DATA_FILE)

if len(df) == 0:
    print("No data to analyse yet.")
    raise SystemExit

print("First 5 rows:")
print(df.head())
print("\nRows and columns:", df.shape)

df["completed"] = df["minutes_spent"] >= df["goal_minutes"]

summary = df.groupby("habit").agg(
    days_logged=("date", "count"),
    days_completed=("completed", "sum"),
    avg_minutes=("minutes_spent", "mean"),
)
summary["completion_rate"] = (
    summary["days_completed"] / summary["days_logged"] * 100
).round(1)
summary["avg_minutes"] = summary["avg_minutes"].round(1)

print("\nSummary per habit:")
print(summary)

if len(df) < 14:
    print("\nWarning: fewer than 14 records, so these numbers are not reliable.")