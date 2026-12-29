import pandas as pd

df = pd.read_csv("emails.csv")

print("Dataset shape:", df.shape)

print("\nPriority distribution:")
print(df["priority"].value_counts())

print("\nCategory distribution:")
print(df["category"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate emails:", df["email_text"].duplicated().sum())