import pandas as pd

data = pd.DataFrame({
    "message": [
        "Win money now",
        "Hello friend how are you",
        "Free offer just click",
        "Let's meet tomorrow",
        "Claim your prize now",
        "Are you coming today"
    ],
    "label": [1, 0, 1, 0, 1, 0]
})

data["length"] = data["message"].apply(len)

X = data[["length"]]
y = data["label"]

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X, y)

new_message = "Win a free prize"
new_length = len(new_message)

prediction = model.predict([[new_length]])

if prediction[0] == 1:
    print("Spam Message")
else:
    print("Not Spam")