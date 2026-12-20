import numpy as np


np.random.seed(42)

sales = np.random.randint(100, 1000, 120)

print("1D Sales Array:")
print(sales)


sales_matrix = sales.reshape(30, 4)

print("\n30 Days x 4 Stores Sales Matrix:")
print(sales_matrix)


weekly_view = sales_matrix.reshape(3, 10, 4)

print("\nWeekly View (3 x 10 x 4):")
print(weekly_view)



print("\nTotal Sales Per Day:")
print(np.sum(sales_matrix, axis=1))

print("\nTotal Sales Per Store:")
print(np.sum(sales_matrix, axis=0))

print("\nAverage Sales Per Day:")
print(np.mean(sales_matrix, axis=1))

print("\nAverage Sales Per Store:")
print(np.mean(sales_matrix, axis=0))

print("\nStandard Deviation Per Store:")
print(np.std(sales_matrix, axis=0))


print("\nMaximum Sales Per Store:")
print(np.argmax(sales_matrix, axis=0))



print("\nFirst Week Sales:")
print(weekly_view[0])

print("\nFirst Store Sales for All 30 Days:")
print(sales_matrix[:, 0])

print("\nSecond Week, Third Store Sales:")
print(weekly_view[1, :, 2])



threshold = np.percentile(sales_matrix, 90)

outliers = sales_matrix[sales_matrix > threshold]

print("\n90th Percentile Threshold:", threshold)
print("Outlier Sales Values:")
print(outliers)


daily_totals = np.sum(sales_matrix, axis=1, keepdims=True)

percentage_share = (sales_matrix / daily_totals) * 100

print("\nPercentage Share of Each Store Per Day:")
print(np.round(percentage_share, 2))


taxed_sales = sales_matrix * 1.18

print("\nSales After Adding 18% Tax:")
print(np.round(taxed_sales, 2))


cleaned_sales = sales_matrix.astype(float)


cleaned_sales[0, 0] = np.nan
cleaned_sales[5, 2] = np.nan
cleaned_sales[10, 1] = np.nan

print("\nSales Data With Invalid Values:")
print(cleaned_sales)


store_medians = np.nanmedian(cleaned_sales, axis=0)


rows, cols = np.where(np.isnan(cleaned_sales))
cleaned_sales[rows, cols] = store_medians[cols]

print("\nCleaned Sales Matrix:")
print(cleaned_sales)

print("\nQ4.3 Program Executed Successfully!")
