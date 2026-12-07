"""
E-Commerce Sales & Customer Analytics - Exploratory Data Analysis
------------------------------------------------------------------
Reads the Excel-cleaned Olist tables, validates the KPIs used in the Power BI
dashboard and writes the charts to ../images/.

Run from the repository root:
    pip install -r python/requirements.txt
    python python/eda_analysis.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save figures to disk; no window needed
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cleaned"
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 130, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "font.size": 10,
})
BLUE, GOLD, GREEN = "#2563eb", "#d99a00", "#16a34a"


def millions(x, _):
    return f"{x / 1e6:.1f}"


def load(name):
    df = pd.read_excel(DATA / name)
    return df.loc[:, ~df.columns.str.startswith("Unnamed")]  # drop empty Excel columns


# ------------------------------------------------------------------ load
orders = load("clean_orders.xlsx")
customers = load("clean_customers.xlsx")
products = load("clean_products.xlsx")
payments = load("clean_payments.xlsx")
items = load("clean_order_items.xlsx")
print("Rows loaded:", {k: len(v) for k, v in dict(
    orders=orders, customers=customers, products=products,
    payments=payments, order_items=items).items()})

orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])

# revenue = price + freight_value (calculated per order item in Excel)
sales = orders.merge(items, on="order_id", how="inner")
sales_cust = sales.merge(customers, on="customer_id", how="inner")

# ------------------------------------------------------------------ KPIs
total_revenue = items["revenue"].sum()
total_orders = orders["order_id"].nunique()
total_customers = customers["customer_unique_id"].nunique()
aov = items.groupby("order_id")["revenue"].sum().mean()
print(f"\nTotal revenue      : R$ {total_revenue:,.2f}")
print(f"Total orders       : {total_orders:,}")
print(f"Unique customers   : {total_customers:,}")
print(f"Avg. order value   : R$ {aov:,.2f}")

# ------------------------------------------------------------------ monthly trend
monthly = (sales.groupby(sales["order_purchase_timestamp"].dt.to_period("M"))["revenue"]
           .sum().reset_index())
monthly["month"] = monthly["order_purchase_timestamp"].astype(str)
# Sept 2018 is an almost empty month in the source data; the dashboard excludes it too
monthly = monthly[monthly["month"] != "2018-09"].reset_index(drop=True)
peak = monthly.loc[monthly["revenue"].idxmax()]
print(f"Peak month         : {peak['month']}  (R$ {peak['revenue']:,.0f})")

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(monthly["month"], monthly["revenue"], color=BLUE, lw=2.5, marker="o", ms=4)
ax.set_xticks(range(0, len(monthly), 2))
ax.set_xticklabels(monthly["month"][::2], rotation=45, ha="right")
ax.yaxis.set_major_formatter(millions)
ax.set_ylabel("Revenue (R$ millions)")
ax.set_title("Monthly revenue trend", fontweight="bold", loc="left")
ax.annotate(f"Peak: {peak['month']}", (peak["month"], peak["revenue"]),
            xytext=(-80, -4), textcoords="offset points", fontsize=9,
            arrowprops=dict(arrowstyle="->", color="#555"))
fig.tight_layout(); fig.savefig(OUT / "monthly_revenue_trend.png"); plt.close(fig)

# ------------------------------------------------------------------ categories
cat = (sales.merge(products, on="product_id", how="left")
       .groupby("product_category_name")["revenue"].sum().sort_values(ascending=False))
top10_share = cat.head(10).sum() / cat.sum()
print(f"Top-10 categories  : {top10_share:.1%} of revenue (out of {len(cat)} categories)")

fig, ax = plt.subplots(figsize=(8, 4.8))
top = cat.head(10)[::-1]
ax.barh(top.index, top.values, color=BLUE)
ax.xaxis.set_major_formatter(millions)
ax.set_xlabel("Revenue (R$ millions)")
ax.set_title("Top 10 product categories by revenue", fontweight="bold", loc="left")
ax.grid(axis="y", alpha=0)
fig.tight_layout(); fig.savefig(OUT / "top_categories.png"); plt.close(fig)

# ------------------------------------------------------------------ geography
state = sales_cust.groupby("customer_state")["revenue"].sum().sort_values(ascending=False)
print(f"Top state share    : {state.index[0]} = {state.iloc[0] / state.sum():.1%}; "
      f"top 3 = {state.head(3).sum() / state.sum():.1%}")

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(state.index, state.values, color=GREEN)
ax.yaxis.set_major_formatter(millions)
ax.set_ylabel("Revenue (R$ millions)")
ax.set_title("Revenue by customer state", fontweight="bold", loc="left")
ax.grid(axis="x", alpha=0)
fig.tight_layout(); fig.savefig(OUT / "revenue_by_state.png"); plt.close(fig)

city = (sales_cust.groupby("customer_city")["revenue"].sum()
        .sort_values(ascending=False).head(10))
print("Top cities         :", ", ".join(city.index[:5]), "...")

# ------------------------------------------------------------------ customers
per_customer = (orders.merge(customers, on="customer_id")
                .groupby("customer_unique_id")["order_id"].nunique())
seg = per_customer.apply(lambda n: "New (1 order)" if n == 1 else "Repeat (2+ orders)") \
                  .value_counts()
repeat = seg.get("Repeat (2+ orders)", 0)
print(f"Repeat customers   : {repeat:,} ({repeat / seg.sum():.1%})")

fig, ax = plt.subplots(figsize=(6, 4.2))
bars = ax.bar(seg.index, seg.values, color=[BLUE, GOLD])
ax.bar_label(bars, labels=[f"{v:,}\n({v / seg.sum():.1%})" for v in seg.values], fontsize=9)
ax.set_ylabel("Customers")
ax.set_title("New vs repeat customers", fontweight="bold", loc="left")
ax.set_ylim(0, seg.max() * 1.18)
ax.grid(axis="x", alpha=0)
fig.tight_layout(); fig.savefig(OUT / "new_vs_repeat_customers.png"); plt.close(fig)

top_customers = (sales_cust.groupby("customer_unique_id")["revenue"].sum()
                 .sort_values(ascending=False).head(10))
print(f"Top customer spend : R$ {top_customers.iloc[0]:,.2f}")

# ------------------------------------------------------------------ payments
pay = payments.groupby("payment_type")["payment_value"].sum()
pay = pay[pay > 0].sort_values()
print("Payment mix        :", (pay / pay.sum()).round(3).sort_values(ascending=False).to_dict())

fig, ax = plt.subplots(figsize=(7, 3.6))
ax.barh(pay.index, pay.values, color=GOLD)
ax.xaxis.set_major_formatter(millions)
ax.set_xlabel("Payment value (R$ millions)")
ax.set_title("Payment value by payment type", fontweight="bold", loc="left")
ax.grid(axis="y", alpha=0)
fig.tight_layout(); fig.savefig(OUT / "payment_types.png"); plt.close(fig)

print("\nCharts saved to", OUT)
