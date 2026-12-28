import random

# Same seed gives the same random numbers on every run
random.seed(42)

DURATION = 200  # seconds

# Step 1: Create 5 vehicles
vehicles = []

for i in range(5):
    vehicle = {
        "id": f"V{i + 1}",
        "position": i * 50,                           # metres
        "speed": round(random.uniform(12, 20), 2),    # metres per second
    }
    vehicles.append(vehicle)

# Step 2: Every second, change speed slightly and update position
messages = []

for t in range(DURATION):
    for vehicle in vehicles:
        if t > 0:
            old_speed = vehicle["speed"]
            new_speed = old_speed + random.uniform(-0.5, 0.5)
            new_speed = max(10, min(25, new_speed))   # keep between 10 and 25
            vehicle["position"] += (old_speed + new_speed) / 2
            vehicle["speed"] = new_speed

        message = {
            "vehicle_id": vehicle["id"],
            "timestamp": t,
            "received_at": t,
            "position": round(vehicle["position"], 2),
            "speed": round(vehicle["speed"], 2),
            "label": "normal",
        }
        messages.append(message)

# Step 3: Add labelled attacks (false position, false speed, replay)
ATTACKERS = ["V2", "V4"]

# Messages the attackers can tamper with (not the first one at t = 0)
targets = [m for m in messages if m["vehicle_id"] in ATTACKERS and m["timestamp"] > 0]
chosen = random.sample(targets, 40)   # 40 different messages

# False position: first 20 chosen messages
for message in chosen[:20]:
    offset = random.uniform(3, 100) * random.choice([-1, 1])
    if message["position"] + offset < 0:
        offset = -offset
    message["position"] = round(message["position"] + offset, 2)
    message["label"] = "false_position"

# False speed: other 20 chosen messages
for message in chosen[20:]:
    offset = random.uniform(2, 15) * random.choice([-1, 1])
    if message["speed"] + offset < 0:
        offset = -offset
    message["speed"] = round(message["speed"] + offset, 2)
    message["label"] = "false_speed"

# Replay: send 20 old genuine messages again, 3 to 30 seconds later
old_messages = [m for m in targets if m["label"] == "normal" and m["timestamp"] < DURATION - 30]

for original in random.sample(old_messages, 20):
    replayed = original.copy()
    replayed["received_at"] = original["timestamp"] + random.randint(3, 30)
    replayed["label"] = "replay"
    messages.append(replayed)

# Put all messages in the order they are received
messages.sort(key=lambda m: m["received_at"])

# Count each label
counts = {}
for message in messages:
    counts[message["label"]] = counts.get(message["label"], 0) + 1

print("Total messages:", len(messages))
print(counts)

# Show one example of each attack
for label in ["false_position", "false_speed", "replay"]:
    for message in messages:
        if message["label"] == label:
            print(message)
            break

# Step 4: Save all messages to data/messages.csv
import csv

with open("data/messages.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=messages[0].keys())
    writer.writeheader()
    writer.writerows(messages)

print("Saved to data/messages.csv")
