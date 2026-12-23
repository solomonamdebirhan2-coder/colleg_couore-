print("=============🚀🚀🚀🚀🚀🚀🚀🚀🚀=====================")
print("WELL COME TO MY DATA SCINCE JURNY 🚀")
import pandas as pd 
df = pd.read_csv('customer_data.csv') 
print(df.isnull().sum())
print(df.isnull().values.any())