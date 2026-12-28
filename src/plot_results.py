import matplotlib.pyplot as plt

names = ["Precision", "Recall", "F1"]
rules = [98, 98, 98]   # from results/evaluation.txt
ml = [68, 70, 69]

x = range(len(names))
plt.bar([i - 0.2 for i in x], rules, width=0.4, label="Rules")
plt.bar([i + 0.2 for i in x], ml, width=0.4, label="ML")
plt.xticks(x, names)
plt.ylabel("Percent")
plt.title("Rule-based vs Isolation Forest")
plt.ylim(0, 120)
plt.legend()
plt.savefig("results/comparison.png")
