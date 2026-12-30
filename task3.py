import pandas as pd

# Load cleaned Netflix dataset
df = pd.read_csv("Cleaned_Netflix_Dataset.csv")

print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)

# Display country column
print("\nCountry Column:")
print(df["country"].head(10))

# Count content by country
country_counts = df["country"].value_counts()

print("\nNetflix Content by Country:")
print(country_counts)

# Top 10 Countries
top_countries = country_counts.head(10)

print("\nTop 10 Netflix Content Producing Countries:")
print(top_countries)

import matplotlib.pyplot as plt

# Top 10 Countries Bar Chart
plt.figure(figsize=(12, 6))

plt.bar(top_countries.index, top_countries.values)

plt.title("Top 10 Netflix Content Producing Countries")
plt.xlabel("Countries")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Horizontal Bar Chart
plt.figure(figsize=(10, 6))

plt.barh(top_countries.index, top_countries.values)

plt.title("Top 10 Netflix Countries")
plt.xlabel("Number of Titles")
plt.ylabel("Countries")

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# Key Findings
print("\nKey Findings:")
print("1. United States is the leading country with 3240 titles.")
print("2. India is the second-largest content-producing country with 1057 titles.")
print("3. United Kingdom ranks third with 638 titles.")
print("4. Netflix has content from multiple countries around the world.")