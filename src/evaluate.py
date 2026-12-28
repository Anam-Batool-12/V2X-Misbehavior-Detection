import csv

files = {
    "Rules": "results/rule_predictions.csv",
    "ML": "results/ml_predictions.csv",
}

for name, path in files.items():
    with open(path, newline="") as file:
        messages = list(csv.DictReader(file))

    tp = fp = fn = 0
    for message in messages:
        attack = message["label"] != "normal"
        alarm = message["predicted"] != "normal"

        if attack and alarm:
            tp += 1     # attack caught
        elif alarm:
            fp += 1     # false alarm
        elif attack:
            fn += 1     # attack missed

    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    f1 = 2 * precision * recall / (precision + recall)

    print(f"{name}: TP={tp} FP={fp} FN={fn}")
    print(f"  Precision={precision:.0%} Recall={recall:.0%} F1={f1:.0%}")
