import csv

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

with open("results/rule_predictions.csv", newline="") as file:
    messages = list(csv.DictReader(file))

vehicles = ["V1", "V2", "V3", "V4", "V5"]
last_time = max(int(m["received_at"]) for m in messages)

fig, ax = plt.subplots(figsize=(12, 5))
alarm_count = 0


def update(t):
    """Draw one second of the data."""
    global alarm_count
    if t == 0:
        alarm_count = 0

    ax.clear()
    now = [m for m in messages if int(m["received_at"]) == t]

    for message in now:
        row = vehicles.index(message["vehicle_id"])
        position = float(message["position"])

        if message["predicted"] == "normal":
            ax.plot(position, row, "gs", markersize=14)
        else:
            alarm_count += 1
            ax.plot(position, row, "rX", markersize=14)
            ax.annotate(message["predicted"], (position, row),
                        xytext=(0, 12), textcoords="offset points",
                        ha="center", color="red")

    positions = [float(m["position"]) for m in now]
    ax.set_xlim(min(positions) - 100, max(positions) + 100)
    ax.set_ylim(-0.5, 4.8)
    ax.set_yticks(range(5), vehicles)
    ax.set_xlabel("Reported position (m)")
    ax.set_title(f"Time: {t} s    Alarms so far: {alarm_count}")


animation = FuncAnimation(fig, update, frames=range(last_time + 1),
                          interval=300, repeat=False)
plt.show()
