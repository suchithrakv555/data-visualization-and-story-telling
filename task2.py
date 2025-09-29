import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

# ------------------- CREATE FOLDER -------------------
if not os.path.exists("charts"):
    os.makedirs("charts")

# ------------------- LOAD DATA -------------------
df = pd.read_csv(r"C:\Users\RLJIT LIBRARY\Desktop\task2\Sample - Superstore.csv", encoding="latin-1")

print("Dataset Shape:", df.shape)
print(df.head())

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# ------------------- STORY 1: Sales Trend -------------------
sales_trend = df.groupby(df['Order Date'].dt.to_period("M"))['Sales'].sum()

plt.figure(figsize=(12,6))
sales_trend.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid()
plt.savefig("charts/monthly_sales_trend.png")
plt.show()

# ------------------- STORY 2: Sales by Category -------------------
plt.figure(figsize=(8,6))
sns.barplot(x="Category", y="Sales", data=df, estimator=sum, ci=None)
plt.title("Sales by Category")
plt.savefig("charts/sales_by_category.png")
plt.show()

# ------------------- STORY 3: Top 10 Products by Sales -------------------
top_products = df.groupby("Product Name")['Sales'].sum().nlargest(10)

plt.figure(figsize=(10,6))
top_products.plot(kind="bar")
plt.title("Top 10 Products by Sales")
plt.ylabel("Sales")
plt.savefig("charts/top_products.png")
plt.show()

# ------------------- STORY 4: Sales by Region -------------------
plt.figure(figsize=(8,6))
sns.barplot(x="Region", y="Sales", data=df, estimator=sum, ci=None)
plt.title("Sales by Region")
plt.savefig("charts/sales_by_region.png")
plt.show()

# ------------------- INTERACTIVE: Profit vs Sales -------------------
fig = px.scatter(df, x="Sales", y="Profit", color="Category", hover_data=["Sub-Category"])
fig.write_html("charts/sales_vs_profit.html")
fig.show()

print("✅ All charts saved inside 'charts' folder.")