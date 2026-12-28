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

for message in messages[:10]:
    print(message)

print("Total messages:", len(messages))

# Step 3: Add labelled attacks (false position, false speed, replay)
# Step 4: Save all messages to data/messages.csv
