# Threat Model

## System
Vehicles send a message every 1 second with vehicle_id, timestamp, position and speed.
A detector checks every message it receives.

## Attacker can
- Send messages with a valid key (insider attacker)
- Change the position or speed in its own message
- Resend old messages

## Attacker cannot
- Change other vehicles' sensors, code or keys

## Attacks
1. False position: The attacker sends a wrong position in its message.
2. False speed: The attacker sends a wrong speed in its message.
3. Replay: The attacker sends an old message again.

## Out of scope
Sybil, flooding, radio jamming
