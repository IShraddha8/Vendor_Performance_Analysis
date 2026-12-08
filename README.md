<div align="center">

# 📦 Vendor Performance Analysis

### Turning 12.8M sales and 2.3M purchase records into procurement and profitability decisions

![Python](https://img.shields.io/badge/Python-Pandas%20%7C%20NumPy%20%7C%20SciPy-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-T--SQL%20(SQL%20Server)-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Statistics](https://img.shields.io/badge/Statistics-T--Test%20%7C%20Confidence%20Intervals-6A5ACD?style=for-the-badge)

<img src="docs/images/dashboard_overview.jpg" alt="Vendor Performance Power BI dashboard" width="900">

**[Overview](#-project-overview) · [Insights](#-key-business-insights) · [Dashboard](#-power-bi-dashboard) · [SQL](#-sql-analysis) · [Statistics](#-statistical-analysis--hypothesis-testing) · [Run it](#-installation--execution)**

</div>

---

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [Business Problem](#-business-problem)
3. [Objectives](#-project-objectives)
4. [Dataset](#-dataset)
5. [Tools & Technologies](#-tools--technologies)
6. [Architecture & Workflow](#-architecture--workflow)
7. [Data Cleaning & Preprocessing](#-data-cleaning--preprocessing)
8. [Exploratory Data Analysis](#-exploratory-data-analysis)
9. [SQL Analysis](#-sql-analysis)
10. [Vendor Performance Analysis](#-vendor-performance-analysis)
11. [Statistical Analysis & Hypothesis Testing](#-statistical-analysis--hypothesis-testing)
12. [Key Business Insights](#-key-business-insights)
13. [Power BI Dashboard](#-power-bi-dashboard)
14. [Recommendations](#-key-findings--recommendations)
15. [Business Impact](#-business-impact)
16. [Notes on Interpretation](#-notes-on-interpretation)
17. [Repository Structure](#-repository-structure)
18. [Installation & Execution](#-installation--execution)
19. [Skills Demonstrated](#-skills-demonstrated)
20. [Author](#-author)

---

## 🎯 Project Overview

This project analyses **vendor performance, procurement efficiency and profitability** for a multi-store retailer of wine and spirits. Raw transactional data (**~1.8 GB**, including **12,825,363 sales rows** and **2,372,474 purchase rows**) is aggregated in SQL Server into a single vendor-brand summary table (**10,692 rows**), analysed in Python, validated with statistical tests, and presented in a Power BI dashboard.

<table>
<tr>
<td align="center"><h3>$450.02M</h3>Total Sales</td>
<td align="center"><h3>$319.63M</h3>Total Purchases</td>
<td align="center"><h3>$138.74M</h3>Gross Profit</td>
<td align="center"><h3>32.27%</h3>Profit Margin</td>
<td align="center"><h3>$8.35M</h3>Unsold Capital</td>
</tr>
</table>

<sub>KPI values are taken from the Power BI dashboard.</sub>

## 💼 Business Problem

A retailer buying from many vendors needs to know **which suppliers deserve volume, which deliver margin, and which tie up cash in slow-moving stock**. The data is spread across six tables and millions of rows, so these questions cannot be answered without consolidating it first.

## ✅ Project Objectives

- Consolidate purchases, prices, sales and freight into one analysis-ready vendor summary table.
- Measure vendor and brand profitability (gross profit, profit margin).
- Quantify **vendor concentration risk** with a Pareto analysis.
- Identify vendors with **slow inventory turnover** and unsold inventory value.
- Examine how **order size relates to unit purchase price**.
- Test statistically whether **high-volume and low-volume vendors differ in profit margin**.
- Deliver an executive dashboard for procurement decisions.

## 🗂 Dataset

The raw data is not stored in this repo (size). See [`data/README.md`](data/README.md) and [`data/data.txt`](data/data.txt) for the download link and table descriptions.

| Table | Rows | Purpose |
|---|---:|---|
| `sales` | 12,825,363 | Sales transactions (quantity, dollars, excise tax, vendor) |
| `purchases` | 2,372,474 | Purchase transactions (vendor, PO, quantity, dollars) |
| `purchase_prices` | 12,261 | Actual price & purchase price by vendor/brand |
| `vendor_invoice` | 5,543 | Invoices per PO, including freight |
| `begin_inventory` | 206,529 | Opening inventory |
| `end_inventory` | 224,489 | Closing inventory |
| **`vendor_sales_summary`** *(derived)* | **10,692** | Vendor × brand summary, 18 columns |

## 🛠 Tools & Technologies

| Area | Tools |
|---|---|
| Language | Python (Pandas, NumPy, SciPy, Matplotlib, Seaborn) |
| Database | Microsoft SQL Server Express, T-SQL (CTEs, joins, aggregations) |
| Integration | SQLAlchemy, pyodbc, Python `logging` |
| Visualisation | Power BI |
| Environment | Jupyter Notebook |

## 🏗 Architecture & Workflow

```mermaid
flowchart LR
    A[(Raw tables<br/>sales · purchases · prices<br/>invoices · inventory)] --> B[SQL Server<br/>CTE aggregation]
    B --> C[Python<br/>cleaning & feature engineering]
    C --> D[(vendor_sales_summary<br/>10,692 rows)]
    D --> E[EDA & statistical testing<br/>t-test · confidence intervals]
    D --> F[Power BI dashboard]
    E --> G[Project report<br/>& recommendations]
    F --> G
```

## 🧹 Data Cleaning & Preprocessing

Implemented in [`notebooks/Exploratory Data Analysis.ipynb`](notebooks/Exploratory%20Data%20Analysis.ipynb) and [`src/get_vendor_summary.py`](src/get_vendor_summary.py):

| Step | Detail |
|---|---|
| Null handling | 178 vendor-brand rows had no sales data (purchased but not sold) → filled with `0` |
| Whitespace | 9,137 `VendorName` values contained stray whitespace → trimmed |
| Type fix | `Volume` converted from text to `float` |
| Filter | `PurchasePrice > 0` applied in the purchase aggregation |
| Feature engineering | 4 new metrics (below) |

| Metric | Formula |
|---|---|
| `GrossProfit` | `TotalSalesDollars − TotalSalesQuantity × PurchasePrice` |
| `ProfitMargin` | `GrossProfit / TotalSalesDollars × 100` |
| `StockTurnover` | `TotalSalesQuantity / TotalPurchaseQuantity` |
| `SalesToPurchaseRatio` | `TotalSalesDollars / TotalPurchaseDollars` |

## 🔍 Exploratory Data Analysis

The [project report](reports/Comprehensive%20Project%20Report.pdf) documents distribution, correlation and outlier checks on the 10,692-record summary table.

<details>
<summary><b>📊 Summary statistics, distributions and correlations (click to expand)</b></summary>
<br>

<img src="docs/images/summary_statistics.png" alt="Summary statistics" width="800">

- Average profit margin across records: **31.2%**; average sales per record **$42.2K** vs purchase cost **$30.1K**.
- Stock turnover averages **1.71** but ranges from **0.00 to 274.5**, separating fast-movers from stagnant stock.
- Before cleaning, margins fell as low as **−174%**; after cleaning, the distribution centres between roughly **20% and 50%**.
- Sales, purchases and excise tax are strongly right-skewed; freight cost is multi-modal.

<img src="docs/images/feature_distributions.png" alt="Feature distributions" width="800">
<img src="docs/images/correlation_heatmap.png" alt="Correlation heatmap" width="800">

</details>

## 🧮 SQL Analysis

The core query uses three CTEs (`FreightSummary`, `PurchaseSummary`, `SalesSummary`) joined on vendor and brand. Full files are in [`sql/`](sql/).

<details>
<summary><b>View the vendor summary query</b></summary>

```sql
WITH FreightSummary AS (
    SELECT VendorNumber, SUM(Freight) AS FreightCost
    FROM vendor_invoice
    GROUP BY VendorNumber
),
PurchaseSummary AS (
    SELECT p.VendorNumber, p.VendorName, p.Brand, p.Description, p.PurchasePrice,
           pp.Volume, pp.Price AS ActualPrice,
           SUM(p.Quantity) AS TotalPurchaseQuantity,
           SUM(p.Dollars)  AS TotalPurchaseDollars
    FROM purchases p
    JOIN purchase_prices pp ON p.Brand = pp.Brand
    WHERE p.PurchasePrice > 0
    GROUP BY p.VendorNumber, p.VendorName, p.Brand, p.Description,
             p.PurchasePrice, pp.Volume, pp.Price
),
SalesSummary AS (
    SELECT VendorNo, Brand,
           SUM(SalesDollars) AS TotalSalesDollars, SUM(SalesPrice) AS TotalSalesPrice,
           SUM(SalesQuantity) AS TotalSalesQuantity, SUM(ExciseTax) AS TotalExciseTax
    FROM sales
    GROUP BY VendorNo, Brand
)
SELECT ps.*, ss.TotalSalesDollars, ss.TotalSalesPrice, ss.TotalSalesQuantity,
       ss.TotalExciseTax, fs.FreightCost
FROM PurchaseSummary ps
LEFT JOIN SalesSummary   ss ON ps.VendorNumber = ss.VendorNo AND ps.Brand = ss.Brand
LEFT JOIN FreightSummary fs ON ps.VendorNumber = fs.VendorNumber
ORDER BY ps.TotalPurchaseDollars DESC;
```
<sub>Condensed for readability; the exact query is in <a href="sql/01_vendor_sales_summary.sql"><code>sql/01_vendor_sales_summary.sql</code></a>.</sub>
</details>

**Why pre-aggregate?** Joining 12.8M sales rows with 2.3M purchase rows on every dashboard refresh is expensive; storing the result in `vendor_sales_summary` makes reporting faster.

## 🏆 Vendor Performance Analysis

<img src="docs/images/top10_vendors_brands.png" alt="Top 10 vendors and brands by sales" width="850">

| # | Vendor | Sales | Purchase share |
|--:|---|---:|---:|
| 1 | Diageo North America | $68.74M | 15.94% |
| 2 | Martignetti Companies | $40.62M | 8.58% |
| 3 | Pernod Ricard USA | $32.25M | 7.54% |
| 4 | Jim Beam Brands Company | $31.86M | 7.54% |
| 5 | Bacardi USA | $24.91M | 5.48% |
| 6 | Constellation Brands | $24.47M | 4.87% |
| 7 | E & J Gallo Winery | $18.50M | 3.82% |
| 8 | Brown-Forman Corp | $18.48M | 4.23% |
| 9 | Ultra Beverage Company | $17.45M | 3.99% |
| 10 | M S Walker Inc | $15.33M | 3.36% |
| | **Top 10 combined** | | **65.35%** |

**Top brands:** Jack Daniels No 7 Black ($7.96M), Tito's Handmade Vodka ($7.40M), Grey Goose Vodka ($7.21M), Capt Morgan Spiced Rum ($6.36M), Absolut 80 Proof ($6.24M).

<table>
<tr>
<td width="50%"><img src="docs/images/pareto_vendor_contribution.png" alt="Pareto chart"></td>
<td width="50%"><img src="docs/images/vendor_dependency_donut.png" alt="Vendor dependency donut"></td>
</tr>
</table>

### 💤 Inventory velocity & capital health

<table>
<tr>
<td width="50%"><img src="docs/images/low_stock_turnover_vendors.png" alt="Lowest stock turnover vendors"></td>
<td width="50%"><img src="docs/images/unsold_inventory_by_vendor.png" alt="Unsold inventory value by vendor"></td>
</tr>
</table>

- Lowest stock turnover: **Truett Hurst (0.04)**, **Ira Goldman & Williams (0.075)**, **Uncorked (0.22)**, **Vineyard Brands (0.26)**, **Loyal Dog Winery (0.31)**.
- Highest unsold inventory value: **Diageo ($980.08K)**, **Martignetti ($872.08K)**, **Jim Beam ($810.30K)**.

### 💎 "Hidden gem" brands

Brands with profit margin above **38%** and sales below **$300** are flagged as high-margin, low-visibility candidates for promotion or better shelf placement.

<img src="docs/images/hidden_gems_scatter.png" alt="Hidden gem brands" width="800">

## 📐 Statistical Analysis & Hypothesis Testing

### 1. Order size vs unit purchase price
Orders were segmented into **Small / Medium / Large**. Average unit purchase price falls sharply as order size grows, by **approximately 73% from Small to Large**.

<img src="docs/images/bulk_purchasing_boxplot.png" alt="Bulk purchasing box plot" width="650">

### 2. Do top vendors earn higher margins than low vendors?
As described in the report, the top 25% and bottom 25% by `TotalSalesDollars` were compared on profit margin.

| Group | Mean margin | 95% CI |
|---|---:|---|
| Top vendors (high volume) | 31.86% | (31.57%, 32.15%) |
| Low vendors (low volume) | 33.01% | (32.77%, 33.26%) |

<img src="docs/images/profit_margin_ci_comparison.png" alt="Confidence interval comparison" width="800">

**Independent two-sample t-test**

| | |
|---|---|
| H₀ | No difference in mean profit margin between the groups |
| H₁ | Mean profit margins differ |
| t-statistic | **−5.9978** |
| p-value | **< 0.001** (reported as 0.0000) |
| Decision | **Reject H₀** at α = 0.05 |

**Interpretation:** low-volume vendors show a margin about **1.15 percentage points higher** than high-volume vendors, and the confidence intervals do not overlap.

## 💡 Key Business Insights

<table>
<tr>
<td width="50%" valign="top">

### 🛒 Bigger orders, lower unit price
Moving from **Small to Large** orders is associated with an **~73% lower** average unit purchase price.

</td>
<td width="50%" valign="top">

### 📈 Smaller vendors earn higher margins
**33.01%** (low-volume) vs **31.86%** (high-volume); statistically significant (t = −5.9978).

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⚠️ Concentration risk
The **Top 10 vendors = 65.35%** of procurement; **Diageo alone = 15.94%**.

</td>
<td width="50%" valign="top">

### 🧊 Capital tied up in slow stock
**$8.35M** unsold capital; Truett Hurst (0.04) and Ira Goldman (0.075) turn inventory slowest.

</td>
</tr>
</table>

## 🖥 Power BI Dashboard

<div align="center">
<img src="docs/images/dashboard_overview.jpg" alt="Power BI dashboard" width="900">
</div>

The dashboard contains KPI cards (sales, purchases, gross profit, margin, unsold capital), purchase contribution by vendor, top vendors and brands by sales, low-performing vendors (stock turnover) and low-performing brands (profit margin vs sales).

📁 Original file: [`dashboard/Dashboard.pbix`](dashboard/Dashboard.pbix) (open with Power BI Desktop).

## 🚀 Key Findings & Recommendations

| # | Finding | Recommendation |
|--:|---|---|
| 1 | Large orders carry far lower unit prices than small ones | **Consolidate small, fragmented orders** into larger purchases |
| 2 | Smaller vendors earn higher average margins (33.01% vs 31.86%) | **Expand high-margin, low-volume vendors/brands** alongside core suppliers |
| 3 | Top 10 vendors hold 65.35% of purchases | **Protect volume partners, but reduce dependency risk** |
| 4 | Some vendors turn stock very slowly; Diageo & Martignetti hold the most unsold value | **Monitor stock levels** to avoid dead capital |
| 5 | High-margin, low-sales brands exist (margin > 38%, sales < $300) | **Promote these "hidden gem" brands** |

## 📈 Business Impact

The analysis gives procurement a data-backed basis to:

- **Consolidate orders** using the observed unit-price gap between order sizes.
- **Balance the vendor portfolio** between volume leaders and margin leaders.
- **Prioritise inventory reviews** on vendors with the lowest turnover and highest unsold value.
- **Monitor performance** through a dashboard instead of repeated heavy queries.

> These are analytical findings and recommendations. Realised savings depend on implementation and are not claimed here.

## 📝 Notes on Interpretation

- The **~73%** figure compares **average unit purchase price across order-size tiers**. It is an observed association, not a measured saving, and brand mix can influence it.
- The dashboard margin (**32.27%**) is computed from total sales and gross profit, whereas the **31.2%** in the EDA is the mean of per-record margins.
- `FreightCost` is aggregated per vendor and repeated on each of that vendor's brand rows, so avoid summing it across rows.

## 📁 Repository Structure

```text
Vendor_Performance_Analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── notebooks/
│   └── Exploratory Data Analysis.ipynb   # EDA + summary-table build (outputs preserved)
├── src/
│   └── get_vendor_summary.py             # Pipeline: SQL → clean → feature engineering → DB
├── sql/
│   ├── 01_vendor_sales_summary.sql
│   ├── 02_purchase_summary_exploration.sql
│   └── 03_sales_summary_exploration.sql
├── dashboard/
│   └── Dashboard.pbix                    # Original Power BI dashboard
├── reports/
│   └── Comprehensive Project Report.pdf
├── data/
│   ├── README.md                         # Table descriptions
│   └── data.txt                          # Dataset download link
├── docs/images/                          # Dashboard and report charts
└── demo_synthetic/                       # Small runnable demo (synthetic data, see its README)
```

## ⚙️ Installation & Execution

```bash
git clone https://github.com/IShraddha8/Vendor_Performance_Analysis.git
cd Vendor_Performance_Analysis
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Full pipeline (requires SQL Server)**

1. Install SQL Server Express and **ODBC Driver 17 for SQL Server**.
2. Download the dataset from [`data/data.txt`](data/data.txt) and load the tables into a database named `inventory`.
3. Run the notebook: `jupyter notebook "notebooks/Exploratory Data Analysis.ipynb"`
4. Or run the script: `python src/get_vendor_summary.py` (creates the `vendor_sales_summary` table; logs go to `logs/`).
5. Open `dashboard/Dashboard.pbix` in Power BI Desktop.

**Quick demo (no database server needed)**

```bash
cd demo_synthetic
python generate_data.py && python ingestion_db.py && python eda_summary.py && python analysis.py
```

> ⚠️ The demo uses **small synthetic data** (SQLite). Its numbers are for illustration only and are **not** the project results above.

## 🧠 Skills Demonstrated

| Category | Skills |
|---|---|
| **SQL** | CTEs, multi-table joins, aggregation on multi-million-row tables, summary-table design |
| **Python** | Pandas, NumPy, SQLAlchemy, logging, reusable functions |
| **Data cleaning** | Null handling, type conversion, whitespace and outlier treatment |
| **EDA** | Distributions, correlations, Pareto analysis, segmentation |
| **Statistics** | Confidence intervals, independent t-test, hypothesis framing |
| **BI** | Power BI KPI cards, drill-down visuals, executive dashboard design |
| **Business thinking** | Procurement strategy, vendor risk, inventory and working capital |

## 👩‍💻 Author

**IShraddha8** · [GitHub](https://github.com/IShraddha8)

<!-- Add your name and LinkedIn link here -->
