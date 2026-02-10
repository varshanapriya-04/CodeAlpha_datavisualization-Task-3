import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [1200, 1500, 1800, 1600, 2000],
    "Profit": [300, 400, 500, 450, 600]
}
df = pd.DataFrame(data)
print(df)

# Line Chart – Sales Trend

plt.figure()
plt.plot(df["Month"], df["Sales"])
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Trend")
plt.show()


# Bar Chart – Profit Comparison

plt.figure()
plt.bar(df["Month"], df["Profit"])
plt.xlabel("Month")
plt.ylabel("Profit")
plt.title("Monthly Profit Analysis")
plt.show()


# Scatter Plot – Sales vs Profit

plt.figure()
sns.scatterplot(x="Sales", y="Profit", data=df)
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.title("Sales vs Profit Relationship")
plt.show()
