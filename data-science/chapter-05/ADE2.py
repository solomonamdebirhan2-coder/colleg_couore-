
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../datasets/sales_data_cleaned.csv")

# Display first and last rows
print(df.head())
print(df.tail())

# Random sample
print(df.sample(5))

# Dataset dimensions
print(df.shape)

# Column names
print(df.columns)

# Data types and non-null counts
print(df.info())

# Statistical summary
print(df.describe(include="all"))

# Unique values per column
print(df.nunique())

# Number of missing values
print(df.isnull().sum())

# Duplicate rows
print(df.duplicated().sum())

# Example numerical dataset for statistics
marks = pd.Series([60, 70, 70, 80, 100])

print("Mean:", marks.mean())
print("Median:", marks.median())
print("Mode:", marks.mode().tolist())

print("Minimum:", marks.min())
print("Maximum:", marks.max())

print("Range:", marks.max() - marks.min())

print("Variance:", marks.var())
print("Standard deviation:", marks.std())

print("Q1:", marks.quantile(0.25))
print("Q3:", marks.quantile(0.75))

print("IQR:", marks.quantile(0.75) - marks.quantile(0.25))

