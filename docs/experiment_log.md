# Experiment Log

## Step 1: Seed and range test

| Run | Change | Observation | Output file |
|---|---|---|---|
| 1 | seed 42, range(5) | Baseline speeds, V1 = 17.12 | results/run1_seed42.txt |
| 2 | seed removed, range(5) | Speeds changed | results/run2_no_seed.txt |
| 3 | seed removed, range(8) | 8 vehicles, speeds changed again | results/run3_no_seed_8.txt |
| 4 | seed 42, range(8) | First 5 speeds same as run 1, V6 to V8 added | results/run4_seed42_8.txt |
| 5 | seed 42, range(5) | Same output as run 1 | results/run5_seed42_5.txt |

**Learned:** A fixed seed makes the results reproducible.

## Step 2: Vehicle movement

- 5 vehicles, 200 seconds, 1000 normal messages.
- Speed changes by at most 0.5 m/s each second and stays between 10 and 25 m/s.
- Position uses the average of old and new speed.
- Check: V1 at t=1 is 17.21 m, which matches (17.12 + 17.30) / 2.
- Output file: results/step2_output.txt

## Step 3 and 4: Attacks and dataset

- Attackers: V2 and V4.
- 20 false position, 20 false speed and 20 replay messages.
- Total 1020 messages: 960 normal, 60 attack.
- Dataset saved to data/messages.csv.
