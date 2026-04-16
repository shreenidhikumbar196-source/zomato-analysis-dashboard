import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("zomato.csv")

# ----------------------------
# Basic Info
# ----------------------------
print("Shape:", df.shape)
print(df.info())

# ----------------------------
# Data Cleaning
# ----------------------------

# Drop duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df.dropna(inplace=True)

# Convert rate column (if exists)
if 'rate' in df.columns:
    df['rate'] = df['rate'].astype(str).str.replace('/5', '')
    df['rate'] = pd.to_numeric(df['rate'], errors='coerce')

# ----------------------------
# EDA Questions
# ----------------------------

# 1. Which city has most restaurants?
if 'city' in df.columns:
    print("\nTop Cities:")
    print(df['city'].value_counts().head(10))

# 2. Most popular cuisines
if 'cuisines' in df.columns:
    print("\nTop Cuisines:")
    print(df['cuisines'].value_counts().head(10))

# 3. Average rating by city
if 'city' in df.columns and 'rate' in df.columns:
    print("\nAverage Rating by City:")
    print(df.groupby('city')['rate'].mean().sort_values(ascending=False).head(10))

# ----------------------------
# Visualizations
# ----------------------------

sns.set(style="whitegrid")

# Top cities plot
if 'city' in df.columns:
    plt.figure(figsize=(10,5))
    df['city'].value_counts().head(10).plot(kind='bar')
    plt.title("Top Cities with Most Restaurants")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Top cuisines plot
if 'cuisines' in df.columns:
    plt.figure(figsize=(10,5))
    df['cuisines'].value_counts().head(10).plot(kind='bar')
    plt.title("Top Cuisines")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()