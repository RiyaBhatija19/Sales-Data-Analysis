# Sales Data Analysis using Pandas

A complete data analytics project analyzing retail sales performance using the Sample Superstore dataset — covering data cleaning, feature engineering, exploratory analysis, advanced Pandas techniques, visualizations, and business insights.

## Business Context

A retail company wants to analyze its sales performance across different regions, customer segments, and product categories to improve profitability and make data-driven business decisions.

## Dataset

**Name:** Sample Superstore
**Domain:** Retail Sales
**Type:** Structured CSV Dataset

Contains order details, customer information, product details, geographic data, and business metrics (Sales, Quantity, Discount, Profit).

## Key Findings

**1. Discount-Driven Losses in Central Region (Furniture)**
Central region's Furniture category was the only Region+Category combination showing a loss (-$2,871), driven by consistently high discount rates (30-60%) on those orders. A dataset-wide scatter plot confirmed profit declines sharply once discount exceeds 50%.
*Recommendation:* Cap discounts at 20-30%, especially for Furniture in Central, and review why this region's discounting differs from others.

**2. Regional Performance Gap**
West region generates $108,418 in profit versus Central's $39,706 — nearly 2.7x lower. Part of this gap is explained by the Furniture-discount issue above, though it's worth investigating whether Central's broader sales practices also differ from other regions.

**3. Outlier Order**
The highest single order ($22,638.48) is ~100x the average order value ($229.86). Worth investigating individually (bulk purchase vs. data entry error), since such outliers can distort average-based metrics.

## Project Workflow

**Data Understanding** — Explored dataset structure using `head()`, `tail()`, `sample()`, `shape`, `columns`, `info()`, `describe()`, and `dtypes` to understand the data before any analysis.

**Data Cleaning** — Checked for missing values (none found) and duplicate rows (none found). Converted `Order Date` and `Ship Date` from object to datetime type to enable time-based analysis.

**Feature Engineering** — Created new columns: `Shipping Days` (Ship Date − Order Date), `Order Month`/`Order Year` (extracted from Order Date), `Profit Margin` (Profit ÷ Sales), `Sales Category` and `Profit Category` (Low/Medium/High bins using `pd.cut()`).

**Exploratory Data Analysis** — Calculated total revenue ($2.3M), average and highest order values, best and worst-selling products by quantity, and highest-profit vs loss-making products. Identified that popularity (units sold) doesn't necessarily correlate with profitability.

**Advanced Pandas** — Used `pivot_table()` to break down Profit by Region and Category simultaneously, `apply()`/`lambda` to create a simple Profit/Loss label per order, and `query()` to filter and confirm the discount-loss pattern at the individual order level.

**Visualizations** — Built a bar chart (Profit by Region), scatter plot (Discount vs Profit — the strongest visual evidence of the discount-loss relationship), heatmap (Region × Category Profit), bar chart (Sales Category distribution), and line chart (Yearly Sales Trend, showing consistent growth from 2015-2017).

**Business Insights** — Synthesized the three key findings above, each with a specific, actionable recommendation.

## Tools Used

Python, Pandas, Matplotlib, Seaborn, Jupyter Notebook

## Files

- `Sales_Analysis.ipynb` — full analysis notebook with code, documentation, and visualizations
- `Sample - Superstore.csv` — dataset

---
*Part of my Data Science placement preparation portfolio.*
