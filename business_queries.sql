-- SQLite-compatible business queries.
-- Import the Excel sheet as a table named amazon_sales.
-- Column names below match the supplied workbook; quote identifiers where needed.

-- 1. Overall sales, profit, orders, units and AOV
SELECT
    SUM(Total_Sales_INR) AS total_sales_inr,
    SUM(Profit_INR) AS total_profit_inr,
    COUNT(DISTINCT Order_ID) AS total_orders,
    SUM(Quantity) AS total_units,
    ROUND(SUM(Total_Sales_INR) / NULLIF(COUNT(DISTINCT Order_ID), 0), 2) AS average_order_value
FROM amazon_sales;

-- 2. Monthly sales and profit trend
SELECT
    strftime('%Y-%m', Order_Date) AS sales_month,
    SUM(Total_Sales_INR) AS monthly_sales_inr,
    SUM(Profit_INR) AS monthly_profit_inr
FROM amazon_sales
GROUP BY strftime('%Y-%m', Order_Date)
ORDER BY sales_month;

-- 3. Category performance
SELECT Category, SUM(Total_Sales_INR) AS sales_inr,
       SUM(Profit_INR) AS profit_inr, SUM(Quantity) AS units_sold
FROM amazon_sales
GROUP BY Category
ORDER BY sales_inr DESC;

-- 4. Top 10 products by sales
SELECT Product, SUM(Total_Sales_INR) AS sales_inr
FROM amazon_sales
GROUP BY Product
ORDER BY sales_inr DESC
LIMIT 10;

-- 5. Order status and rates
WITH order_status AS (
    SELECT Order_ID, MAX(Order_Status) AS Order_Status
    FROM amazon_sales
    GROUP BY Order_ID
)
SELECT Order_Status, COUNT(*) AS order_count,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM order_status), 2) AS order_pct
FROM order_status
GROUP BY Order_Status
ORDER BY order_count DESC;

-- 6. Payment method sales and profit
SELECT Payment_Method, SUM(Total_Sales_INR) AS sales_inr,
       SUM(Profit_INR) AS profit_inr
FROM amazon_sales
GROUP BY Payment_Method
ORDER BY sales_inr DESC;

-- 7. Fulfilment sales and profit
SELECT Fulfillment, SUM(Total_Sales_INR) AS sales_inr,
       SUM(Profit_INR) AS profit_inr
FROM amazon_sales
GROUP BY Fulfillment
ORDER BY sales_inr DESC;

-- 8. State-wise sales, profit and orders
SELECT Ship_State, SUM(Total_Sales_INR) AS sales_inr,
       SUM(Profit_INR) AS profit_inr, COUNT(DISTINCT Order_ID) AS orders
FROM amazon_sales
GROUP BY Ship_State
ORDER BY sales_inr DESC;
