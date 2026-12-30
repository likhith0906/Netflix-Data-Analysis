import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Cleaned_Netflix_Dataset.csv")

print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)

# Display release years
print("\nRelease Years:")
print(df["release_year"].head(10))

# Count content released each year
year_counts = df["release_year"].value_counts().sort_index()

print("\nNetflix Content Released by Year:")
print(year_counts)

# Top 10 Release Years
top_years = year_counts.sort_values(ascending=False).head(10)

print("\nTop 10 Release Years:")
print(top_years)

import matplotlib.pyplot as plt

# Release Year Trend Line Chart
plt.figure(figsize=(12, 6))

plt.plot(year_counts.index, year_counts.values, marker="o")

plt.title("Netflix Content Release Year Trend")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.grid(True)
plt.tight_layout()
plt.show()


# Top 10 Release Years Bar Chart
plt.figure(figsize=(10, 6))

plt.bar(top_years.index.astype(str), top_years.values)

plt.title("Top 10 Netflix Release Years")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Key Findings
print("\nKey Findings:")
print("1. 2018 had the highest number of releases with 1146 titles.")
print("2. 2017 and 2019 each had 1030 titles.")
print("3. Content releases increased significantly from 2015 to 2018.")
print("4. Releases decreased after 2019 in this dataset.")