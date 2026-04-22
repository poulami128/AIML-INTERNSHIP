import pandas as pd
data = {
    "Name": ["Alice", "Bob", "alice", "Charlie", None],
    "Age": [25, None, 25, 30, 22],
    "Marks": [85, 90, 85, None, 70]
}

df = pd.DataFrame(data)
df_before = df.copy()
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Name"] = df["Name"].str.lower().str.strip()
df = df.drop_duplicates()
print("\n===== BEFORE CLEANING =====")
print(df_before)
print("\n===== AFTER CLEANING =====")
print(df)
print("\nRows before cleaning:", df_before.shape[0])
print("Rows after cleaning:", df.shape[0])