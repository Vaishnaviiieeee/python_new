import pandas as pd

df = pd.read_csv("Sales.csv")

# print(df)
# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.info())
# print(df.describe())

# the product based on price
# exp_product = df[df["Price"] > 1000]
# print(exp_product)

# Filtering the data based on multiplee conditions
# result = df[(df["Category"] == "Electronics") & (df["Price"] > 100)]
# print(result)

# sort the products by price
# sorted_df = df.sort_values(by = "Price", ascending = False)
# print(sorted_df)

# Sort based on multiple column
sort_df = df.sort_values(by = ["Category","Price"], ascending = [True, False])
print(sort_df)