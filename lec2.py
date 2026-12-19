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
# sort_df = df.sort_values(by = ["Category","Price"], ascending = [True, False])
# print(sort_df)

# HANDELING MISSING VALUES

# date = {
#     "Name": ["Rohan","Harshita","Chitra","Rohan","Amey","Chitra"],
#     "Marks":[85,74,None,91,None,85],
#     "Attendance":[72,57,None,85,57,None]
# }

# df = pd.DataFrame(date)
# print(df.isnull())
# print(df.isnull().sum())

# remove records containing missing values
# clean_df=df.dropna()
# print(clean_df)

# fill missing values
# df = ["Marks"].fillna(df["Marks"].mean())
# df["Attendance"].fillna(df["Attendance"].mean(), inplace=True)
# print(df)  

# Bar char-product revenue
# df.groupby("product")["Revenue"].sum().plot(kind="bar", title = "product revenue")

# istogram
sensor_data["Temperature"].plot(kind="hist", title = "Temperature variation")
