
import pandas as pd

# 1. Load dataset
df = pd.read_csv("Dataset.csv")

print("Original Dataset Shape:", df.shape)

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove duplicate records
print("\nDuplicate Records:", df.duplicated().sum())
df = df.drop_duplicates()

# 4. Standardize columns
df["country"] = df["country"].str.strip()

df["rating"] = df["rating"].str.strip().str.upper()

df["type"] = df["type"].str.strip().str.title()
df["type"] = df["type"].replace({"Tv Show": "TV Show"})

# 5. Export cleaned dataset
df.to_csv("Cleaned_Netflix_Dataset.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned dataset exported successfully!")
