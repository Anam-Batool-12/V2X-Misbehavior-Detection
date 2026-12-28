# V2X Misbehavior Detection

A learning project that compares rule-based and machine learning methods
for detecting false vehicle messages. 

## Research question
Which method detects false V2X messages better on this dataset:
simple rules or an Isolation Forest model?

## Data
Synthetic data: 5 vehicles, 200 seconds, seed 42.
1020 messages: 960 normal, 20 false position, 20 false speed, 20 replay.

## Methods
- Rules: message age, speed change and position consistency.
- ML: Isolation Forest (contamination=0.06) on the same three features.

## Results

| Method | Precision | Recall | F1 |
|---|---|---|---|
| Rules | 98% | 98% | 98% |
| Isolation Forest | 68% | 70% | 69% |

![Rules vs ML](results/comparison.png)

## Visualization
Green squares are accepted messages. A red X is a message flagged by the rule detector.

![Detection results](results/simulation.png)

## Limitations
- The data is synthetic. It has no GPS noise, radio delay or sudden braking.
- I designed the data and the rules, which favours the rules.
- The model's reference is the previous message, even if it was false.
- contamination was chosen knowing the share of attacks.
- Replayed messages keep their old timestamp.

## How to run                                                                                                                          pip install -r requirements.txt
python3 src/generate_messages.py
python3 src/rule_detector.py
python3 src/ml_detector.py
python3 src/evaluate.py
python3 src/plot_results.py
python3 src/visualize.py

##  AI Assistance Disclosure
I used AI tools specifically to assist with:
Isolation Forest model implementation.
Data visualization.
Evaluation code and results analysis.

I chose the research direction, conducted the experiments, and reviewed the implementation and experimental findings. I also examined and refined the AI-assisted contributions as part of my learning process.
