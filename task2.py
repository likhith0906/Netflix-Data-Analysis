import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Cleaned_Netflix_Dataset.csv")

print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)
# Count Movies and TV Shows
content_counts = df["type"].value_counts()

print("\nNetflix Content Distribution:")
print(content_counts)

# Calculate content percentages
content_percentage = (content_counts / len(df)) * 100

print("\nContent Percentage:")
print(content_percentage.round(2))

import matplotlib.pyplot as plt

# Bar Chart - Netflix Content Distribution
plt.figure(figsize=(8, 5))

plt.bar(content_counts.index, content_counts.values)

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.show()

# Pie Chart - Content Percentage
plt.figure(figsize=(7, 7))

plt.pie(
    content_counts.values,
    labels=content_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Netflix Content Distribution")
plt.show()

# Key Findings
print("\nKey Findings:")
print("1. Movies make up 69.69% of Netflix content.")
print("2. TV Shows make up 30.31% of Netflix content.")
print("3. Movies are more common than TV Shows on Netflix.")