import pandas as pd

df = pd.read_csv(r"C:\Users\amiab\OneDrive\Desktop\inventory-optimization\data\inventory_data_raw.csv")

print("/n before cleaning")
print(df.head())

print(df.info())

df.isnull().sum()

#convert date into datetime
df["date"] = pd.to_datetime(df["date"], errors= "coerce")

#standardize product name
df["product_name"] = df["product_name"].astype(str).str.title()

#remove invalid reorder_value
df = df[df["reorder_level"].notna()]
df = df[df["reorder_level"] >= 0]

#handel missing value
df["units_sold"] = df["units_sold"].fillna(0)

median_stock = df["stock_on_hand"].median()
df["stock_on_hand"] = df["stock_on_hand"].fillna(median_stock)

#remove duplicates
df = df.drop_duplicates()

print("/n after cleaning")
print(df.head())

print(df.info())

# Save cleaned dataset
df.to_csv(r"C:\Users\amiab\OneDrive\Desktop\inventory-optimization\data\inventory_data_clean.csv", index=False)
print("\nCleaned data saved to data/inventory_data_clean.csv")







