import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Marks": [85, 90, 78, 88, 92],
    "Age": [21, 22, 20, 21, 23]
}
df = pd.DataFrame(data)

# ------------------ BAR CHART ------------------
plt.figure()
plt.bar(df["Name"], df["Marks"])
plt.title("Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# ------------------ PIE CHART ------------------
plt.figure()
plt.pie(df["Marks"], labels=df["Name"], autopct="%1.1f%%")
plt.title("Marks Distribution")
plt.show()

# ------------------ HISTOGRAM ------------------
plt.figure()
plt.hist(df["Marks"], bins=5)
plt.title("Marks Frequency")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()