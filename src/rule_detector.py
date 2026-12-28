import csv

MAX_AGE = 1             # seconds
MAX_SPEED_CHANGE = 2    # m/s per second
MAX_POSITION_ERROR = 5  # metres


def check_message(message, last):
    """Return the detector's decision for one message."""
    timestamp = int(message["timestamp"])
    received_at = int(message["received_at"])
    position = float(message["position"])
    speed = float(message["speed"])

    # Rule 1: freshness
    if received_at - timestamp > MAX_AGE:
        return "replay"

    # First message from a vehicle: nothing to compare with
    if last is None:
        return "normal"

    time_difference = timestamp - int(last["timestamp"])
    last_speed = float(last["speed"])
    last_position = float(last["position"])

    # Rule 2: speed change
    if abs(speed - last_speed) > MAX_SPEED_CHANGE * time_difference:
        return "false_speed"

    # Rule 3: position consistency
    average_speed = (last_speed + speed) / 2
    expected = last_position + average_speed * time_difference
    if abs(position - expected) > MAX_POSITION_ERROR:
        return "false_position"

    return "normal"


with open("data/messages.csv", newline="") as file:
    messages = list(csv.DictReader(file))

last_accepted = {}

for message in messages:
    vehicle = message["vehicle_id"]
    result = check_message(message, last_accepted.get(vehicle))
    message["predicted"] = result

    # Only remember messages that passed every rule
    if result == "normal":
        last_accepted[vehicle] = message

with open("results/rule_predictions.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=messages[0].keys())
    writer.writeheader()
    writer.writerows(messages)

# The label is used only here, to check the results
for label in ["normal", "false_position", "false_speed", "replay"]:
    group = [m for m in messages if m["label"] == label]
    flagged = [m for m in group if m["predicted"] != "normal"]
    print(f"{label}: {len(flagged)} flagged out of {len(group)}")
