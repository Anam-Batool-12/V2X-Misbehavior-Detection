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
