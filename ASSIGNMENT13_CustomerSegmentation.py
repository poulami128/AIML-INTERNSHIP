import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = pd.DataFrame({
    "income": [15, 16, 17, 18, 60, 62, 63, 65, 25, 27, 28, 30],
    "score":  [39, 40, 41, 42, 80, 82, 83, 85, 20, 22, 23, 25]
})

X = data[["income", "score"]]

model = KMeans(n_clusters=3)
model.fit(X)

data["cluster"] = model.labels_

print(data)

plt.figure()
plt.scatter(data["income"], data["score"], c=data["cluster"])
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()
