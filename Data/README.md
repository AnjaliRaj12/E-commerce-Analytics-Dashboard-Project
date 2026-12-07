# Data

**Source:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle, CC BY-NC-SA 4.0).
Real, anonymised orders placed on the Olist marketplace in Brazil between **Sept 2016 and Oct 2018**. All money values are in **Brazilian Real (R$)**.

| Folder | Contents |
|---|---|
| `raw/` | Original Olist CSV files (zipped): orders, customers, products, order items, payments |
| `cleaned/` | Tables after Excel cleaning, used by the SQL, Python and Power BI steps |

## Cleaning steps (Excel)
- Removed duplicate records and unnecessary columns
- Fixed data types (dates, numeric price and freight)
- Standardised city and state names
- Replaced missing product categories with `Unknown`
- Added `order_month` and `order_year` from the purchase timestamp
- Created `revenue = price + freight_value` at order-item level

## Cleaned tables

| File | Rows | Key columns |
|---|---:|---|
| `clean_orders.xlsx` | 99,441 | `order_id`, `customer_id`, `order_status`, `order_purchase_timestamp`, `order_month`, `order_year` |
| `clean_customers.xlsx` | 99,441 | `customer_id`, `customer_unique_id`, `customer_city`, `customer_state` |
| `clean_order_items.xlsx` | 102,425 | `order_id`, `product_id`, `price`, `freight_value`, `revenue` |
| `clean_products.xlsx` | 32,951 | `product_id`, `product_category_name` |
| `clean_payments.xlsx` | 103,886 | `order_id`, `payment_type`, `payment_installments`, `payment_value` |

> `customer_id` is created per order; `customer_unique_id` identifies the same person across orders and is used for repeat-customer analysis.
