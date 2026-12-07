import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset and parse dates
df = pd.read_csv("retail_sales_dataset.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M")

# 2. Aggregate metrics for charts
cat_sales = df.groupby("Product Category")["Total Amount"].sum().sort_values(ascending=True)
monthly_sales = df.groupby("Month")["Total Amount"].sum()
gender_avg = df.groupby("Gender")["Total Amount"].mean()

# 3. Create visual dashboard layout
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 3, figsize=(17, 5.2))
fig.suptitle("Retail Sales Data Visualization — Key Business Drivers", fontsize=14, fontweight="bold", y=1.02)

# Chart 1: Total Sales by Category
bars1 = axes[0].barh(cat_sales.index, cat_sales.values, color=["#93c5fd", "#60a5fa", "#1d4ed8"])
axes[0].set_title("Total Sales by Category")
axes[0].set_xlabel("Total Sales (USD)")
axes[0].set_xlim(0, cat_sales.values.max() * 1.2)
for bar in bars1:
    w = bar.get_width()
    axes[0].text(w + 3000, bar.get_y() + bar.get_height() / 2, f"${w:,.0f}", va="center", fontsize=9, fontweight="bold")

# Chart 2: Monthly Sales Trend
m_labels = [str(m) for m in monthly_sales.index]
axes[1].plot(m_labels, monthly_sales.values, marker="o", color="#2563eb", linewidth=2)
axes[1].set_title("Monthly Sales Trend")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Total Sales (USD)")
axes[1].tick_params(axis="x", rotation=45)

# Chart 3: Average Order Value by Gender
bars3 = axes[2].bar(gender_avg.index, gender_avg.values, width=0.5, color=["#60a5fa", "#1e3a8a"])
axes[2].set_title("Average Order Value by Gender")
axes[2].set_ylabel("Average Order Value (USD)")
axes[2].set_ylim(0, gender_avg.values.max() * 1.25)
for bar in bars3:
    h = bar.get_height()
    axes[2].text(bar.get_x() + bar.get_width() / 2, h + 10, f"${h:,.2f}", ha="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("task3_sales_visualization.png", dpi=200, bbox_inches="tight")
print("Saved task3_sales_visualization.png")