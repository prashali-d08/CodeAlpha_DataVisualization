import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load & prepare data
df = pd.read_csv("retail_sales_dataset.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M")
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 70],
    labels=["18-25", "26-35", "36-45", "46-55", "56+"]
)

total_rev = df["Total Amount"].sum()
aov = df["Total Amount"].mean()
median_ov = df["Total Amount"].median()

cat_sales = df.groupby("Product Category")["Total Amount"].sum().sort_values(ascending=True)
monthly_sales = df.groupby("Month")["Total Amount"].sum()
full_months = monthly_sales.drop(pd.Period("2024-01"))
age_sales = df.groupby("Age_Group", observed=False)["Total Amount"].sum()
gender_sales = df.groupby("Gender")["Total Amount"].sum()

# 2. Build dashboard layout
sns.set_theme(style="white")
fig = plt.figure(figsize=(16, 9.5), facecolor="#f8fafc")
gs = fig.add_gridspec(3, 3, height_ratios=[0.9, 2.2, 2.1], hspace=0.42, wspace=0.28)

kpis = [
    ("TOTAL REVENUE", f"${total_rev:,.0f}", "Across 1,000 retail orders"),
    ("AVG ORDER VALUE", f"${aov:,.2f}", f"Median: ${median_ov:,.0f}"),
    ("PEAK FULL MONTH", f"${full_months.max():,.0f}", f"{full_months.idxmax()} (Low: {full_months.idxmin()} ${full_months.min():,})")
]

for idx, (label, big_val, sub_val) in enumerate(kpis):
    ax_kpi = fig.add_subplot(gs[0, idx])
    ax_kpi.set_facecolor("#ffffff")
    for spine in ax_kpi.spines.values():
        spine.set_edgecolor("#cbd5e1")
        spine.set_linewidth(1.2)
    ax_kpi.set_xticks([])
    ax_kpi.set_yticks([])
    ax_kpi.text(0.06, 0.72, label, fontsize=9, fontweight="bold", color="#64748b", transform=ax_kpi.transAxes)
    ax_kpi.text(0.06, 0.36, big_val, fontsize=20, fontweight="bold", color="#0f172a", transform=ax_kpi.transAxes)
    ax_kpi.text(0.06, 0.10, sub_val, fontsize=9, color="#334155", transform=ax_kpi.transAxes)

# Monthly Trend
ax_trend = fig.add_subplot(gs[1, :2])
ax_trend.set_facecolor("#ffffff")
m_labels = [str(m) for m in monthly_sales.index]
m_vals = monthly_sales.values
ax_trend.plot(m_labels, m_vals, marker="o", linewidth=2.4, color="#2563eb")
ax_trend.fill_between(range(len(m_vals)), m_vals, alpha=0.14, color="#3b82f6")
ax_trend.set_title("Monthly Sales Trend", fontsize=11.5, fontweight="bold", color="#0f172a", loc="left", pad=8)
ax_trend.set_ylabel("Revenue (USD)", fontsize=9.5)
ax_trend.set_ylim(0, 62000)
ax_trend.grid(axis="y", linestyle="--", alpha=0.5)
ax_trend.tick_params(axis="x", rotation=35, labelsize=8.5)
sns.despine(ax=ax_trend)

peak_i = list(monthly_sales.index).index(full_months.idxmax())
low_i = list(monthly_sales.index).index(full_months.idxmin())
ax_trend.scatter([peak_i], [m_vals[peak_i]], color="#16a34a", s=85, zorder=5)
ax_trend.annotate(f"Peak: ${m_vals[peak_i]:,}", xy=(peak_i, m_vals[peak_i]),
                  xytext=(peak_i - 1.7, m_vals[peak_i] + 4500),
                  arrowprops=dict(arrowstyle="->", color="#16a34a"),
                  fontsize=8.5, fontweight="bold", color="#15803d")
ax_trend.scatter([low_i], [m_vals[low_i]], color="#dc2626", s=85, zorder=5)
ax_trend.annotate(f"Low: ${m_vals[low_i]:,}", xy=(low_i, m_vals[low_i]),
                  xytext=(low_i - 0.8, m_vals[low_i] - 9000),
                  arrowprops=dict(arrowstyle="->", color="#dc2626"),
                  fontsize=8.5, fontweight="bold", color="#b91c1c")

# Revenue by Category
ax_cat = fig.add_subplot(gs[1, 2])
ax_cat.set_facecolor("#ffffff")
bars_cat = ax_cat.barh(cat_sales.index, cat_sales.values, color=["#93c5fd", "#60a5fa", "#1d4ed8"], height=0.55)
ax_cat.set_title("Revenue by Category", fontsize=11.5, fontweight="bold", color="#0f172a", loc="left", pad=8)
ax_cat.set_xlabel("Revenue (USD)", fontsize=9.5)
ax_cat.set_xlim(0, cat_sales.values.max() * 1.32)
ax_cat.grid(axis="x", linestyle="--", alpha=0.5)
sns.despine(ax=ax_cat)
for bar in bars_cat:
    w = bar.get_width()
    ax_cat.text(w + 2500, bar.get_y() + bar.get_height() / 2, f"${w:,.0f}",
                va="center", fontsize=8.5, fontweight="bold", color="#0f172a")

# Revenue by Age Group
ax_age = fig.add_subplot(gs[2, :2])
ax_age.set_facecolor("#ffffff")
bars_age = ax_age.bar([str(a) for a in age_sales.index], age_sales.values, width=0.52, color="#2563eb")
ax_age.set_title("Revenue by Customer Age Group", fontsize=11.5, fontweight="bold", color="#0f172a", loc="left", pad=8)
ax_age.set_ylabel("Revenue (USD)", fontsize=9.5)
ax_age.set_ylim(0, age_sales.values.max() * 1.22)
ax_age.grid(axis="y", linestyle="--", alpha=0.5)
sns.despine(ax=ax_age)
for bar in bars_age:
    h = bar.get_height()
    ax_age.text(bar.get_x() + bar.get_width() / 2, h + 1800, f"${h:,.0f}",
                ha="center", fontsize=8.5, fontweight="bold", color="#0f172a")

# Revenue by Gender
ax_gen = fig.add_subplot(gs[2, 2])
ax_gen.set_facecolor("#ffffff")
bars_gen = ax_gen.bar(gender_sales.index, gender_sales.values, width=0.48, color=["#60a5fa", "#1e3a8a"])
ax_gen.set_title("Revenue by Gender", fontsize=11.5, fontweight="bold", color="#0f172a", loc="left", pad=8)
ax_gen.set_ylabel("Revenue (USD)", fontsize=9.5)
ax_gen.set_ylim(0, gender_sales.values.max() * 1.25)
ax_gen.grid(axis="y", linestyle="--", alpha=0.5)
sns.despine(ax=ax_gen)
for bar in bars_gen:
    h = bar.get_height()
    pct = h / total_rev * 100
    ax_gen.text(bar.get_x() + bar.get_width() / 2, h + 3500, f"${h:,.0f}\n({pct:.1f}%)",
                ha="center", fontsize=8.5, fontweight="bold", color="#0f172a")

fig.suptitle("Retail Sales Executive Dashboard (Python / Matplotlib & Seaborn)", fontsize=15, fontweight="bold", color="#0f172a", y=0.96)
plt.savefig("task3_sales_dashboard.png", dpi=200, bbox_inches="tight")
print("Saved task3_sales_dashboard.png")