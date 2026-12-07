# Task 3: Data Visualization Dashboard — Retail Sales

## Overview
This project builds a Python-based executive sales dashboard (`task3_sales_dashboard.png`) from `retail_sales_dataset.csv` using `pandas`, `matplotlib`, and `seaborn`. It presents headline revenue KPIs alongside monthly sales momentum, product category totals, age-group spending, and gender distribution.

## Dashboard Preview
![Retail Sales Executive Dashboard](task3_sales_dashboard.png)

## Key Insights
- **Headline KPIs:** Total sales across 1,000 transactions equal **$456,000**, with an average order value of **$456.00** and a median order value of **$135.00**.
- **Monthly Trend:** Among full months, **May 2023 (`2023-05`)** reached the peak at **$53,150**, while **September 2023 (`2023-09`)** recorded the lowest full-month sales at **$23,620**.
- **Product Categories:** **Electronics** leads with **$156,905**, followed closely by **Clothing** (**$155,580**) and **Beauty** (**$143,515**).
- **Customer Demographics:** Shoppers aged **46–55** (**$100,690**) and **26–35** (**$98,480**) generate the highest age-bracket revenue, while **Female** (**$232,840**, **51.1%**) and **Male** (**$223,160**, **48.9%**) buyers contribute nearly balanced totals.

## Repository Files
- `dashboard.py` — Python script generating the KPI summary, charts, and `task3_sales_dashboard.png`.
- `retail_sales_dataset.csv` — Retail sales dataset (1,000 transactions).
- `task3_sales_dashboard.png` — Exported executive dashboard image.
- `README.md` — Documentation, insights, and run instructions.

## How to Run
```bash
python -m pip install pandas matplotlib seaborn
python dashboard.py
