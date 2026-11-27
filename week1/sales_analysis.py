import pandas as pd

raw_data = {
    "month": ["January", "February", "March", "April", "May", "June"],
    "revenue": [80000, 85000, 82000, 95000, 110000, 130000],
    "products_sold": [400, 420, 410, 450, 500, 550],
}

data = pd.DataFrame(raw_data)


print("Data:\n", data)
print("")

### Part A Data Analysis
total_sales_revenue = data["revenue"].sum();
print(f"Total sales revenue: {total_sales_revenue}")

average_monthly_revenue = data["revenue"].mean()
print(f"Average monthly revenue: {average_monthly_revenue}")

highest_revenue_index = data["revenue"].idxmax()
highest_revenue_month =  data["month"][highest_revenue_index]
print(f"Highest revenue month: {highest_revenue_month}")

lowest_revenue_index = data["revenue"].idxmin()
lowest_revenue_month =  data["month"][lowest_revenue_index]
print(f"Lowest revenue month: {lowest_revenue_month}")

total_products_sold = data["products_sold"].sum();
print(f"Total number of products sold: {total_products_sold}")

data["average_revenue_per_product"] = data["revenue"] / data["products_sold"]
print("Average revenue per_product:")
print(data[["month", "average_revenue_per_product"]])

jan_revenue = data.iloc[0]["revenue"];
jun_revenue = data.iloc[-1]["revenue"];
percentage_increase_jan_june = (jun_revenue - jan_revenue) / jan_revenue * 100
print(f"Increase in revenue from {data.iloc[0]["month"]} to {data.iloc[-1]["month"]}: {percentage_increase_jan_june}%")
print()

### Part B Identifying Trends
# 1. Did revenue increase consistently every month?
# Almost. It fell only in March.

# 2. Which month experienced a decline in revenue compared with the previous month?
# March

# 3.How much did revenue change between February and March, in dollars and as a percentage?
feb_revenue = data.iloc[1]["revenue"];
mar_revenue = data.iloc[2]["revenue"];
change_feb_march_dollar = mar_revenue - feb_revenue
change_feb_march_percent = (mar_revenue - feb_revenue) / feb_revenue * 100
print(f"Change between February and March: {change_feb_march_dollar}$")
print(f"Change between February and March: {change_feb_march_percent:.2f}%")

# 4. Did the number of products sold increase between January and June?
# Yes

# 5. Did average revenue per product increase between January and June?
# Yes

### Part C Business Interpretation
# 1. Identify three key findings about the company's sales performance.
# Conpany is doing great.

# 2. Explain whether revenue growth appears to be associated with increasing sales volume, increasing average revenue per product, or both.
# Both

# 3. Recommend two actions the company could take to improve its sales performance.
# a) sell more product units
# b) sell more expensive products
