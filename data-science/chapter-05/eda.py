
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================
# 1. LOAD CLEANED DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "datasets" / "sales_data_cleaned.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET INFORMATION ==========")

print("Shape:", df.shape)
print("\nFirst five rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nDataset information:")
df.info()


# ==========================================
# 2. DESCRIPTIVE STATISTICS
# ==========================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

print("\nNumber of unique values:")
print(df.nunique())

print("\nCustomer segment distribution:")
print(df["segment"].value_counts())

print("\nState distribution:")
print(df["state"].value_counts())

print("\nTop 10 cities:")
print(df["city"].value_counts().head(10))


# ==========================================
# 3. UNIVARIATE ANALYSIS
# ==========================================

# Customer segment
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="segment",
    order=df["segment"].value_counts().index
)

plt.title("Number of Customers by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# Top 10 states
plt.figure(figsize=(10, 5))

df["state"].value_counts().head(10).plot(
    kind="bar"
)

plt.title("Top 10 States by Customer Count")
plt.xlabel("State")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ==========================================
# 4. BIVARIATE ANALYSIS
# ==========================================

# Segment by state
top_states = df["state"].value_counts().head(10).index

filtered_df = df[df["state"].isin(top_states)]

plt.figure(figsize=(12, 6))

sns.countplot(
    data=filtered_df,
    x="state",
    hue="segment"
)

plt.title("Customer Segments Across Top 10 States")
plt.xlabel("State")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ==========================================
# 5. CITY ANALYSIS
# ==========================================

top_cities = df["city"].value_counts().head(10)

plt.figure(figsize=(10, 6))

top_cities.sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Cities by Customer Count")
plt.xlabel("Number of Customers")
plt.ylabel("City")
plt.tight_layout()
plt.show()


# ==========================================
# 6. FINAL EDA SUMMARY
# ==========================================

print("\n========== EDA SUMMARY ==========")

print("Total customer records:", len(df))

print("Unique customer IDs:", df["id"].nunique())

print("Unique customer names:", df["name"].nunique())

print("Number of segments:", df["segment"].nunique())

print("Number of states:", df["state"].nunique())

print("Number of cities:", df["city"].nunique())

print("\nLargest customer segment:")
print(df["segment"].value_counts().idxmax())

print("\nState with the most customers:")
print(df["state"].value_counts().idxmax())

print("\nCity with the most customers:")
print(df["city"].value_counts().idxmax())

print("\nEDA completed successfully!")
