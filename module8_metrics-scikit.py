import numpy as np
from sklearn.metrics import precision_score, recall_score

N = int(input("Enter N: "))

x = np.zeros(N, dtype=int)
y = np.zeros(N, dtype=int)

for i in range(N):
    x[i] = int(input(f"Point {i + 1} - x (true label): "))
    y[i] = int(input(f"Point {i + 1} - y (predicted label): "))

precision = precision_score(x, y, zero_division=0)
recall = recall_score(x, y, zero_division=0)

print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
