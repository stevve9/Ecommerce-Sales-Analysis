# TOTAL SALES

SELECT
SUM(sales) AS total_sales
FROM sales;

# TOTAL PROFIT
SELECT
SUM(profit) AS total_profit
FROM sales;

# SALES PER category
SELECT
category,
SUM(sales) AS total_sales
FROM sales
GROUP BY category
ORDER BY total_sales DESC;  

# TOP 10 CUSTOMER
SELECT
customer_name,
SUM(sales) AS total_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;

# PROFIT PER REGION
SELECT
region,
SUM(profit) AS total_profit
FROM sales
GROUP BY region
ORDER BY total_profit DESC;

# AVERAGE SHIPPING DAYS
SELECT
AVG(shipping_days) AS average_shipping_days
FROM sales;

# PROFIT MARGIN PER CATEGORY
SELECT
category,
ROUND(AVG(profit_margin),2) AS avg_profit_margin
FROM sales
GROUP BY category;

# DISCOUNT LEVEL
SELECT
discount_level,
COUNT(*) AS total_transaction
FROM sales
GROUP BY discount_level;