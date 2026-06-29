import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Customer": [
        "Aman", "Riya", "Rahul", "Sneha",
        "Karan", "Pooja", "Neha", "Arjun"
    ],
    "City": [
        "Delhi", "Mumbai", "Delhi", "Pune",
        "Mumbai", "Delhi", "Pune", "Lucknow"
    ],
    "Category": [
        "Electronics", "Clothing", "Groceries", "Electronics",
        "Clothing", "Groceries", "Electronics", "Clothing"
    ],
    "Amount": [
        25000, 3500, 1800, 12000,
        5000, 2200, 18000, 4500
    ],
    "Items": [
        2, 5, 12, 1,
        4, 8, 2, 3
    ]
}

df = pd.DataFrame(data)

print("Customer Shopping Analysis")
print(df)

print("\nHead")
print(df.head())

print("\nTail")
print(df.tail())

print("\nInfo")
df.info()

print("\nDescribe")
print(df.describe())

df["Total Amount"] = df["Amount"] * df["Items"]

Highest_shopping_amount = df["Total Amount"].max()
print("\nHighest Shopping Amount:", Highest_shopping_amount)

Lowest_shopping_amount = df["Total Amount"].min()
print("\nLowest Shopping Amount:", Lowest_shopping_amount)

Highest_purchase = df.loc[df["Total Amount"].idxmax()]
print("\nCustomer with Highest Purchase")
print(Highest_purchase)

Lowest_purchase = df.loc[df["Total Amount"].idxmin()]
print("\nCustomer with Lowest Purchase")
print(Lowest_purchase)

High_Amounts = df[df["Total Amount"] > 5000]
print("\nShopping Amount > 5000")
print(High_Amounts)

Delhi_City = df[df["City"] == "Delhi"]
print("\nCustomers from Delhi")
print(Delhi_City)

Electronics_Category = df[df["Category"] == "Electronics"]
print("\nElectronics Category Customers")
print(Electronics_Category)

Total_shopping_amount = df.groupby("City")["Total Amount"].sum()
print("\nCity Wise Total Shopping Amount")
print(Total_shopping_amount)

Average_shopping_amount = df.groupby("Category")["Total Amount"].mean()
print("\nCategory Wise Average Shopping Amount")
print(Average_shopping_amount)

city_counts = df["City"].value_counts()
print("\nCustomers in Each City")
print(city_counts)

df["Discount"] = df["Total Amount"] * 0.05

df["Final Amount"] = df["Total Amount"] - df["Discount"]

df["Percentage Contribution"] = (
    df["Total Amount"] / df["Total Amount"].sum()
) * 100

print("\nPercentage Contribution")
print(df[["Customer", "Percentage Contribution"]])

df = df.sort_values("Final Amount", ascending=False)

print("\nSorted Data")
print(df)

High_buying_Customers = df[
    (df["Amount"] > 5000) & (df["Items"] > 2)
]

print("\nCustomers with Amount > 5000 and Items > 2")
print(High_buying_Customers)

plt.bar(df["Customer"], df["Final Amount"])
plt.title("Customer VS Final Amount")
plt.xlabel("Customer")
plt.ylabel("Final Amount")
plt.show()

City_Total = df.groupby("City")["Total Amount"].sum()

plt.bar(City_Total.index, City_Total.values)
plt.title("City VS Total Shopping Amount")
plt.xlabel("City")
plt.ylabel("Total Amount")
plt.show()