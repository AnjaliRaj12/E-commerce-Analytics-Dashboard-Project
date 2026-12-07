/* =====================================================================
   E-Commerce Sales & Customer Analytics - SQL analysis (MySQL 8)
   ---------------------------------------------------------------------
   Tables (loaded from data/cleaned/*.xlsx):
     orders, customers, products, payments, order_items
   Revenue is calculated per order item as price + freight_value.
   ===================================================================== */

CREATE DATABASE IF NOT EXISTS ecommerce_analytics;
USE ecommerce_analytics;

/* ---------------------------------------------------------------------
   1. DATA OVERVIEW
   --------------------------------------------------------------------- */

-- Preview the orders table
SELECT * FROM orders LIMIT 10;

-- Total orders
SELECT COUNT(*) AS total_orders FROM orders;

-- Total customer records
SELECT COUNT(*) AS total_customers FROM customers;

-- Total products
SELECT COUNT(*) AS total_products FROM products;

-- How many orders were successfully delivered?
SELECT COUNT(*) AS delivered_orders
FROM orders
WHERE order_status = 'delivered';

-- How many orders were placed per year?
SELECT order_year, COUNT(order_id) AS total_orders
FROM orders
GROUP BY order_year
ORDER BY order_year;


/* ---------------------------------------------------------------------
   2. SALES ANALYSIS
   --------------------------------------------------------------------- */

-- Total revenue of the company
SELECT SUM(revenue) AS total_revenue
FROM order_items;

-- Total unique orders
SELECT COUNT(DISTINCT order_id) AS total_unique_orders
FROM orders;

-- Monthly revenue trend (delivered orders only)
SELECT
    o.order_year,
    o.order_month,
    SUM(oi.revenue) AS monthly_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY o.order_year, o.order_month
ORDER BY o.order_year, o.order_month;

-- Top 10 products by revenue
SELECT
    oi.product_id,
    SUM(oi.revenue) AS product_revenue
FROM order_items oi
GROUP BY oi.product_id
ORDER BY product_revenue DESC
LIMIT 10;

-- Category-wise sales performance
SELECT
    p.product_category_name,
    SUM(oi.revenue) AS category_revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY category_revenue DESC;


/* ---------------------------------------------------------------------
   3. CUSTOMER ANALYSIS
   --------------------------------------------------------------------- */

-- Unique customers (customer_unique_id identifies a real person across orders)
SELECT COUNT(DISTINCT customer_unique_id) AS total_unique_customers
FROM customers;

-- New vs repeat customers
SELECT
    CASE WHEN order_count = 1 THEN 'new customer'
         ELSE 'repeat customer'
    END AS customer_type,
    COUNT(*) AS customer_count
FROM (
    SELECT c.customer_unique_id, COUNT(o.order_id) AS order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
) t
GROUP BY customer_type;

-- Number of orders per customer
SELECT
    c.customer_unique_id,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_unique_id
ORDER BY total_orders DESC;

-- Highest-value customers (delivered orders)
SELECT
    c.customer_unique_id,
    SUM(oi.revenue) AS customer_revenue
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id
ORDER BY customer_revenue DESC;


/* ---------------------------------------------------------------------
   4. PAYMENT & REVENUE-LEAKAGE ANALYSIS
   The dataset has no product cost, so true profit cannot be calculated.
   Revenue vs payments is used to look for gaps instead.
   --------------------------------------------------------------------- */

-- Delivered orders where item revenue is higher than the amount paid.
-- NOTE: items and payments are summed in separate sub-queries first.
-- Joining order_items and payments directly would multiply rows
-- (one order has several items AND several payments) and inflate both sums.
SELECT
    o.order_id,
    b.total_payments,
    a.total_revenue
FROM orders o
JOIN (SELECT order_id, SUM(revenue) AS total_revenue
      FROM order_items GROUP BY order_id) a ON o.order_id = a.order_id
JOIN (SELECT order_id, SUM(payment_value) AS total_payments
      FROM payments GROUP BY order_id) b ON o.order_id = b.order_id
WHERE o.order_status = 'delivered'
  AND a.total_revenue > b.total_payments + 0.01;   -- 15 orders in this dataset

-- Lowest-revenue products (proxy for low performers)
SELECT
    oi.product_id,
    SUM(oi.revenue) AS total_revenue
FROM order_items oi
GROUP BY oi.product_id
ORDER BY total_revenue ASC
LIMIT 10;

-- Payment method mix
SELECT
    p.payment_type,
    SUM(p.payment_value) AS total_payment_value
FROM payments p
GROUP BY p.payment_type
ORDER BY total_payment_value DESC;


/* ---------------------------------------------------------------------
   5. GEOGRAPHIC ANALYSIS
   --------------------------------------------------------------------- */

-- State-wise sales performance
SELECT
    c.customer_state,
    SUM(oi.revenue) AS state_revenue
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY state_revenue DESC;

-- City-wise top revenue areas
SELECT
    c.customer_city,
    SUM(oi.revenue) AS city_revenue
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_city
ORDER BY city_revenue DESC
LIMIT 20;
