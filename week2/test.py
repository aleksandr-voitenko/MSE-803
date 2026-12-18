import pandas as pd

orders = pd.DataFrame({
    "order": ["O01", "O02", "O03", "O04", "O05", "O06", "O07", "O08"],
    "method": ["Standard", "Express", "Standard", "Express", "Standard", "Express", "Standard", "Express"],
    "items": [1, 2, 3, 4, 2, 1, 4, 3],
    "value": [12, 23, 31, 38, None, 15, 42, 29],
    "delivery_days": [4, 1, 3, 2, 5, 2, 4, 1],
    "rating": ["Fair", "Excellent", "Good", "Good", "Poor", "Good", "Fair", "Excellent"],
    "late": [True, False, False, False, True, False, True, False]
})

print()
print("Data (5 rows):")
print(orders.head(5))

print()
print("Data types:")
print(orders.dtypes)

print()
print("Empty values:")
print(orders.isna().sum())

print()
print("Filling empty value with mean:")
orders['value'] = orders['value'].fillna(orders['value'].mean())
print(orders)

print()
print("Delivery time by method:")
grouped_delivery_days = orders.groupby(["method"])["delivery_days"]
print(grouped_delivery_days.agg(["count", "mean", "median", "std"]).round(2))