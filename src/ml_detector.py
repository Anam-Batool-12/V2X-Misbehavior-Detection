import csv

# Part 1: read the data and build the features
with open("data/messages.csv", newline="") as file:
    messages = list(csv.DictReader(file))

previous = {}   # previous message received from each vehicle
features = []

for message in messages:
    vehicle = message["vehicle_id"]
    timestamp = int(message["timestamp"])
    position = float(message["position"])
    speed = float(message["speed"])

    age = int(message["received_at"]) - timestamp
    speed_change = 0.0
    position_error = 0.0

    if vehicle in previous:
        last = previous[vehicle]
        time_difference = timestamp - int(last["timestamp"])
        last_speed = float(last["speed"])
        expected = float(last["position"]) + (last_speed + speed) / 2 * time_difference
        speed_change = abs(speed - last_speed)
        position_error = abs(position - expected)

    features.append([age, round(speed_change, 2), round(position_error, 2)])
    previous[vehicle] = message

print("Features built:", len(features))
for row in features[5:10]:
    print(row)

# Part 2: run the Isolation Forest model
from sklearn.ensemble import IsolationForest

model = IsolationForest(contamination=0.06, random_state=42)
results = model.fit_predict(features)

flagged = 0
for result in results:
    if result == -1:
        flagged += 1

print("Messages flagged by the model:", flagged)

# Part 3: check the results (the label is used only here)
for message, result in zip(messages, results):
    message["predicted"] = "anomaly" if result == -1 else "normal"

with open("results/ml_predictions.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=messages[0].keys())
    writer.writeheader()
    writer.writerows(messages)

for label in ["normal", "false_position", "false_speed", "replay"]:
    group = [m for m in messages if m["label"] == label]
    flagged = [m for m in group if m["predicted"] == "anomaly"]
    print(f"{label}: {len(flagged)} flagged out of {len(group)}")
