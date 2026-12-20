import pandas as pd
import numpy as np


data = {
    "Order_ID": range(101, 121),
    "Date": pd.date_range(start="2026-01-01", periods=20, freq="D"),
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "West", "North", "South", "East", "West"
    ],
    "Category": [
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture", "Electronics", "Clothing"
    ],
    "Product": [
        "Laptop", "Shirt", "Chair", "Mobile", "Jeans",
        "Table", "Tablet", "Shoes", "Sofa", "Laptop",
        "Shirt", "Desk", "Mobile", "Jeans", "Chair",
        "Tablet", "Shoes", "Table", "Laptop", "Shirt"
    ],
    "Units_Sold": [
        5, 10, 3, np.nan, 8, 4, 6, 12, 2, 7,
        9, 5, 4, np.nan, 6, 3, 11, 2, 8, 10
    ],
    "Unit_Price": [
        50000, 1200, 7000, 20000, np.nan, 15000, 30000,
        2500, 40000, 50000, 1200, 18000, 20000, 2500,
        np.nan, 30000, 2500, 15000, 50000, 1200
    ]
}

df = pd.DataFrame(data)


df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Sales Data:")
print(df)


df.drop_duplicates(inplace=True)

print("\nData after removing duplicates:")
print(df)


df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)


df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Product"] = df["Product"].fillna(df["Product"].mode()[0])

print("\nData after handling missing values:")
print(df)


df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nSales Data with Total Sales:")
print(df)


print("\nSales from North Region using loc:")
print(df.loc[df["Region"] == "North"])

print("\nFirst 5 rows using iloc:")
print(df.iloc[:5])


region_summary = df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print("\nRegion-wise Sales Summary:")
print(region_summary)


category_summary = df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print("\nCategory-wise Sales Summary:")
print(category_summary)


print("\nStatistical Description:")
print(df.describe())


df.to_csv("sales_cleaned.csv", index=False)
region_summary.to_csv("region_summary.csv")
category_summary.to_csv("category_summary.csv")

print("\nAll analysis completed successfully!")
print("CSV files have been saved.")
