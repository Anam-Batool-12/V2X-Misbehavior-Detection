## Position consistency check

**What does it check?**
It checks whether the position in a new message makes sense, based on the
vehicle's previous position, its speed and the time between the two messages.

**Formula**
expected_position = previous_position + speed * time_difference
error = |reported_position - expected_position|
If error > threshold, raise an alarm.

**Example**
A vehicle is at 100 m and its speed is 10 m/s.
After 2 seconds, it should be at 100 + 10 * 2 = 120 m.
The message says 105 m.
error = |105 - 120| = 15 m.
The threshold is 5 m, so the message is flagged as suspicious.

**Why do we use the absolute value?**
A fake position can be ahead of or behind the expected one. Without the
absolute value, -15 > 5 is false and we would miss the fake message.

**Limitations**
- It assumes the speed stays almost constant between two messages.
- It assumes one straight lane.
- The 5 m threshold is a starting value. We will tune it using normal data.
- An attacker who changes the position by only a few meters can pass this check.
