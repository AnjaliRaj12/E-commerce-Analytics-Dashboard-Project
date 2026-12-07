<div align="center">

# 🛒 E-Commerce Sales & Customer Analytics

**End-to-end analytics project on 99,000+ real marketplace orders — from raw CSVs to an interactive Power BI dashboard and business recommendations.**

![Excel](https://img.shields.io/badge/Excel-Data%20Cleaning-217346?logo=microsoftexcel&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-SQL%20Analysis-4479A1?logo=mysql&logoColor=white)
![Python](https://img.shields.io/badge/Python-pandas%20%7C%20matplotlib-3776AB?logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![License](https://img.shields.io/badge/license-MIT-blue)

<a href="images/dashboard.png"><img src="images/dashboard.png" alt="Power BI dashboard" width="860" /></a>

<sub>Power BI dashboard — KPI cards and monthly revenue trend, with Year and State slicers. The full report (category chart, state map) is in <code>dashboard/ecommerce_dashboard.pbix</code>.</sub>

</div>

---

## 📌 TL;DR

| | |
|---|---|
| **Business question** | How is the business performing, what drives revenue, and where are the growth opportunities? |
| **Data** | [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — 5 tables, ~100k orders, 2016–2018 |
| **Tools** | Excel → MySQL → Python (pandas, matplotlib) → Power BI |
| **Deliverables** | Cleaned data, SQL scripts, Python EDA, interactive dashboard, written insights report |

## 🎯 Business problem

An online marketplace has thousands of transactions but no single view of its performance. This project builds that view and answers:

1. How is **revenue trending** month by month?
2. Which **product categories** generate the most revenue?
3. Who are the **customers** — how many are new vs repeat, and who spends the most?
4. Which **states and cities** drive sales?
5. How do customers **pay**?

## 📊 Key results

| KPI | Value |
|---|---:|
| **Total revenue** (price + freight) | **R$ 14.8 M** |
| **Total orders** | **99,441** |
| **Unique customers** | **96,096** |
| **Average order value** | **R$ 150.04** |
| Delivered orders | 96,478 (97.0 %) |
| Repeat customers | 2,997 (3.1 %) |
| Share of revenue from top 10 categories (of 73) | 63.2 % |
| Share of revenue from São Paulo state | 37.4 % |

> All figures are reproducible with [`python/eda_analysis.py`](python/eda_analysis.py) and match the dashboard KPI cards. Currency is Brazilian Real (R$).

## 🔍 Insights

### 1. Strong growth through 2017, then a plateau
Revenue grew from almost nothing in late 2016 to about **R$ 1 M per month by November 2017**, which is the peak month (R$ 1.09 M, likely holiday / Black Friday demand). From early 2018 monthly revenue stays in a stable **R$ 0.9–1.1 M** band. *(September 2018 is excluded because the source data is almost empty for that month — the dashboard does the same.)*

<img src="images/monthly_revenue_trend.png" width="760" alt="Monthly revenue trend" />

### 2. Revenue is concentrated in a few categories
The **top 10 of 73 categories bring in 63 % of revenue**. Leaders: `beleza_saude` (health & beauty, R$ 1.38 M), `relogios_presentes` (watches & gifts, R$ 1.29 M) and `cama_mesa_banho` (bed, bath & table, R$ 1.15 M).

<img src="images/top_categories.png" width="640" alt="Top categories by revenue" />

### 3. Sales are heavily concentrated geographically
**São Paulo alone is 37 % of revenue; SP, RJ and MG together are 63 %.** São Paulo, Rio de Janeiro and Belo Horizonte are the top cities. Most other states contribute very little, which points to both a dependency risk and an untapped opportunity.

<img src="images/revenue_by_state.png" width="760" alt="Revenue by state" />

### 4. Almost all customers buy only once
Only **3.1 % of customers (2,997) placed a second order**; 96.9 % are one-time buyers. Customer acquisition is healthy, but retention is the biggest gap.

<img src="images/new_vs_repeat_customers.png" width="460" alt="New vs repeat customers" />

### 5. Credit card dominates payments
**Credit cards account for 78 % of payment value**, followed by boleto (bank slip, 18 %), vouchers (2 %) and debit cards (1 %).

<img src="images/payment_types.png" width="520" alt="Payment types" />

## 💡 Recommendations

| Finding | Suggested action |
|---|---|
| Revenue peaks around Nov 2017 | Plan inventory, ads and promotions ahead of the November / Black Friday season |
| 63 % of revenue from 10 categories | Prioritise stock and marketing for top categories; test growth in mid-tier ones |
| 63 % of revenue from SP, RJ, MG | Run regional campaigns and improve delivery coverage in underperforming states |
| Only 3.1 % repeat customers | Add loyalty rewards, post-purchase emails and re-engagement offers |
| 78 % credit-card payments | Keep instalment options prominent; promote boleto / debit to reach card-less buyers |

## 🔄 Workflow

```
Raw Olist CSVs ──► Excel cleaning ──► MySQL analysis ──► Python EDA ──► Power BI dashboard ──► Insights report
```

1. **Excel – cleaning:** removed duplicates, fixed data types and dates, standardised city/state names, handled missing categories, created `order_month`, `order_year` and `revenue = price + freight`.
2. **SQL – analysis:** joins and aggregations for sales trends, top products and categories, new vs repeat customers, high-value customers, payment mix, revenue-vs-payment checks and state/city performance → [`sql/ecommerce_analysis.sql`](sql/ecommerce_analysis.sql)
3. **Python – EDA & validation:** re-computes the KPIs independently of SQL and produces the charts above → [`python/eda_analysis.py`](python/eda_analysis.py)
4. **Power BI – dashboard:** star-schema data model (orders ↔ order items ↔ products, orders ↔ customers, orders ↔ payments), DAX measures for revenue / orders / customers, KPI cards, trend line, category bar chart, state map, Year & State slicers → [`dashboard/ecommerce_dashboard.pbix`](dashboard/ecommerce_dashboard.pbix)
5. **Report:** written summary of findings → [`reports/detailed_insights_report.pdf`](reports/detailed_insights_report.pdf)

## 📁 Repository structure

```
ecommerce-sales-analytics/
├── data/
│   ├── raw/                  # original Olist CSVs (zipped)
│   ├── cleaned/              # Excel-cleaned tables used for analysis
│   └── README.md             # data dictionary and cleaning steps
├── sql/
│   └── ecommerce_analysis.sql
├── python/
│   ├── eda_analysis.py
│   └── requirements.txt
├── dashboard/
│   └── ecommerce_dashboard.pbix
├── reports/
│   └── detailed_insights_report.pdf
├── images/                   # dashboard screenshot + generated charts
├── LICENSE
└── README.md
```

## ▶️ How to reproduce

**Python (charts + KPIs)**
```bash
git clone https://github.com/AnjaliRaj12/ecommerce-sales-analytics.git
cd ecommerce-sales-analytics
pip install -r python/requirements.txt
python python/eda_analysis.py
```
Charts are written to `images/`.

**SQL (MySQL 8)**
1. Import the files in `data/cleaned/` into a database named `ecommerce_analytics` as tables `orders`, `customers`, `products`, `payments`, `order_items` (MySQL Workbench → Table Data Import Wizard).
2. Run [`sql/ecommerce_analysis.sql`](sql/ecommerce_analysis.sql).

**Power BI**
Open `dashboard/ecommerce_dashboard.pbix` in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free). If asked, point the data source to `data/cleaned/`.

## 🧠 Skills demonstrated

- **Data cleaning** – duplicates, types, missing values, standardisation
- **SQL** – multi-table joins, `GROUP BY`, `HAVING`, subqueries, `CASE`, filtering on business rules
- **Python** – pandas merges and group-bys, matplotlib visualisation, reproducible scripts
- **Power BI** – data modelling, DAX measures, interactive dashboard design
- **Business thinking** – turning numbers into insights and recommendations

## ⚠️ Limitations

- The dataset has **no product cost**, so **profit and margins cannot be calculated**. Revenue is defined as item price + freight; revenue-vs-payment gaps are used as a proxy for leakage checks.
- Late-2016 months and September 2018 contain very few orders. September 2018 is excluded from the trend chart; the 2016 points are not reliable for trend conclusions.
- Repeat behaviour is measured within the dataset window only, so it may understate long-term loyalty.
- Product categories are in Portuguese, as in the original data.

## 🗺️ Next steps

- Add RFM customer segmentation and cohort retention analysis
- Add delivery-time and review-score analysis (using the other Olist tables)
- Publish the dashboard online and add a live link here

## 👩‍💻 Author

**Anjali Raj** — aspiring Data Analyst (SQL · Python · Power BI · Excel)
GitHub: [@AnjaliRaj12](https://github.com/AnjaliRaj12)

## 📄 License & data credit

Code is released under the [MIT License](LICENSE). The dataset belongs to Olist and is published on Kaggle under **CC BY-NC-SA 4.0**; please credit the source when reusing it.
