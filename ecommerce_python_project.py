import numpy as np

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('C:/Users/acer/Downloads/ecommerce_data.csv')
print()

print(df.head())
print(df.info())
print()

df = df.dropna()
df = df.drop_duplicates()
df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'])
print()

df['Revenue'] = df['Quantity'] * df['Price']
print()

print("frequent_buyers")
frequent_buyers = df['Customer_ID'].value_counts()
print(frequent_buyers)
print()

print("high_value_customers")
high_value_customers = df.groupby('Customer_ID')['Revenue'].sum().sort_values(ascending=False)
print(high_value_customers)
print()

print("best_selling_products")
best_selling_products = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print(best_selling_products)
print()

print("customer_retention")
customer_retention = df['Customer_ID'].value_counts()
retained_customers = customer_retention[customer_retention > 1]
print(retained_customers)
print()

print("top_customers")
top_customers = df.groupby('Customer_ID')['Revenue'].sum().nlargest(5)
print(top_customers)
print()

print("most_purchased_products")
most_purchased_products = df['Product'].value_counts()
print(most_purchased_products)
print()

print("monthly_revenue")
df['Month'] = df['Purchase_Date'].dt.month
monthly_revenue = df.groupby('Month')['Revenue'].sum()
print(monthly_revenue)
print()

monthly_revenue.plot(kind='line', marker='o')

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.show()

best_selling_products.sort_values(ascending=False).plot(kind='bar')

plt.title("Best Selling Products")
plt.xlabel("Products")
plt.ylabel("Quantity Sold")

plt.show()

city_revenue = df.groupby('City')['Revenue'].sum()
city_revenue.plot(kind='bar')

plt.title("City-wise Revenue")
plt.xlabel("City")
plt.ylabel("Revenue")

plt.show()
