import pandas as pd

sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales_k": [80, 85, 82, 95, 100, 130],
    "numbers": [10, 22, 33, 44, 55, 66]
})

average = sales["sales_k"].mean()
highest_sales = sales["sales_k"].max()
highest_index = sales["sales_k"].idxmax()
highest_month = sales.loc[highest_index, "month"]

lowest_index = sales["sales_k"].idxmin()
lowest_month = sales.loc[lowest_index, "month"]

sales_sum = sales["sales_k"].sum()

sales["avg_price"] = sales["sales_k"] * 1000 / sales["numbers"]

print("Average sales ($k):", average)
print("Average sales ($k):", highest_sales)
print("Highest sales month:", highest_month)
print("Lowest sales month:", lowest_month)
print("Sales sum ($k):", sales_sum)
print(sales[["month", "avg_price"]])
