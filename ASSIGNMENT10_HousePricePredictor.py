import pandas as pd
from sklearn.linear_model import LinearRegression
data = {
    "Area": [500, 800, 1000, 1200, 1500],
    "Price": [100000, 150000, 200000, 250000, 300000]
}

df = pd.DataFrame(data)
X = df[["Area"]]
y = df["Price"]
model = LinearRegression()
model.fit(X, y)
new_data = pd.DataFrame({"Area": [1100]})
predicted_price = model.predict(new_data)

print("Predicted price for 1100 sq.ft:", predicted_price[0])