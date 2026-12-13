import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "data/sample_habits.csv"
OUTPUT_DIR = "images"

df = pd.read_csv(DATA_FILE)

if len(df) == 0:
    print("No data to chart yet.")
    raise SystemExit

df["date"] = pd.to_datetime(df["date"])
df["completed"] = df["minutes_spent"] >= df["goal_minutes"]

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Chart 1: completion rate per habit
rates = df.groupby("habit")["completed"].mean() * 100

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(rates.index, rates.values)
ax.set_title("Completion rate by habit (SAMPLE DATA)")
ax.set_ylabel("Days goal met (%)")
ax.set_ylim(0, 100)
for position, value in enumerate(rates.values):
    ax.text(position, value + 1, f"{value:.1f}%", ha="center")
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "completion_rates.png"))
plt.close(fig)

# Chart 2: total daily minutes with a 7-day average
daily = df.groupby("date")["minutes_spent"].sum()
trend = daily.rolling(7).mean()

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(daily.index, daily.values, alpha=0.4, label="Daily total")
ax.plot(trend.index, trend.values, linewidth=2, label="7-day average")
ax.set_title("Total minutes per day (SAMPLE DATA)")
ax.set_xlabel("Date")
ax.set_ylabel("Minutes")
ax.legend()
fig.autofmt_xdate()
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "daily_minutes_trend.png"))
plt.close(fig)

print("Charts saved in the", OUTPUT_DIR, "folder.")