import pandas as pd

df = pd.read_csv("students.csv")

df = df.dropna()
df = df.drop_duplicates()

df.to_csv("cleaned_students.csv", index=False)

print("Cleaned dataset saved successfully!")
