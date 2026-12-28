import random

# Same seed gives the same random numbers on every run
random.seed(42)

# Step 1: Create 5 vehicles
vehicles = []

for i in range(5):
    vehicle = {
        "id": f"V{i + 1}",
        "position": i * 50,                           # metres
        "speed": round(random.uniform(12, 20), 2),    # metres per second
    }
    vehicles.append(vehicle)

for vehicle in vehicles:
    print(vehicle)

# Step 2: Every second, change speed slightly and update position
# Step 3: Add labelled attacks (false position, false speed, replay)
# Step 4: Save all messages to data/messages.csv
