import json
from datetime import datetime
import matplotlib.pyplot as plt
import mplcursors  # pip install mplcursors

# --------------------------------------------------
# 1. Read JSONL file
# --------------------------------------------------
dates = []
values = []

with open("enriched_output.jsonl", "r", encoding="utf-8") as f:
    for line in f:
        record = json.loads(line)

        value = record.get("value")
        week_start = record.get("week_start")

        if value is None or week_start is None:
            continue

        dates.append(datetime.strptime(week_start, "%Y-%m-%d"))
        values.append(value)

# --------------------------------------------------
# 2. Plot
# --------------------------------------------------
plt.figure(figsize=(12, 6))
line, = plt.plot(dates, values, marker='o')  # Add markers so points are hoverable
plt.xlabel("Week start")
plt.ylabel("Value")
plt.title("Kuusitukki price over time")
plt.tight_layout()

# ----------------- INTERACTIVITY -----------------
cursor = mplcursors.cursor(line, hover=True)  # Create interactive cursor
cursor.connect("add", lambda sel: sel.annotation.set_text(f"{dates[sel.index].strftime('%Y-%m-%d')}\nValue: {values[sel.index]}"))

plt.show()
