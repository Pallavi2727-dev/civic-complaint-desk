from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.metrics import accuracy_score, confusion_matrix
import pandas as pd
from model import train

df = pd.read_csv("complaints.csv")

# prathi problem ki 5 rows (5 places), avi oke group
groups = df.index // 5

pred = cross_val_predict(train(), df["text"], df["category"],
                         groups=groups, cv=StratifiedGroupKFold(n_splits=4))

print("Accuracy:", round(accuracy_score(df["category"], pred) * 100, 1), "%")

labels = sorted(df["category"].unique())
table = confusion_matrix(df["category"], pred, labels=labels)
print(pd.DataFrame(table, index=labels, columns=labels))