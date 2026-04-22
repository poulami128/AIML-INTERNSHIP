import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = pd.DataFrame({
    "age": [18, 20, 22, 25, 30, 35, 40, 45, 50, 55, 60, 65],
    "score": [80, 78, 75, 70, 60, 50, 40, 35, 30, 25, 20, 15]
})

X = data[["age", "score"]]

model = KMeans(n_clusters=3)
model.fit(X)

data["cluster"] = model.labels_

plt.figure()
plt.scatter(data["age"], data["score"], c=data["cluster"])
plt.xlabel("Age")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation (Age vs Spending Score)")
plt.show()