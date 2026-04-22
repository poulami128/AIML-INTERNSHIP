import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

data = pd.DataFrame({
    "movie": ["Movie1", "Movie2", "Movie3", "Movie4"],
    "action": [9, 8, 2, 1],
    "comedy": [1, 2, 8, 9],
    "label": ["Action", "Action", "Comedy", "Comedy"]
})

X = data[["action", "comedy"]]
y = data["label"]

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

new_movie = pd.DataFrame([[7, 3]],columns=['action','comedy'])

prediction = model.predict(new_movie)

print("Recommended Category:", prediction[0])