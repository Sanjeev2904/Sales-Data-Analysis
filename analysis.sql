-- SQL examples for a table named sales.
-- Import sales_data.csv into your SQL database and name the table `sales`.

-- 1. Total revenue
SELECT SUM(Quantity * Price) AS total_revenue
FROM sales;

-- 2. Number of distinct orders
SELECT COUNT(DISTINCT OrderID) AS total_orders
FROM sales;

-- 3. Revenue by product
SELECT Product, SUM(Quantity * Price) AS revenue
FROM sales
GROUP BY Product
ORDER BY revenue DESC;

-- 4. Revenue by city
SELECT City, SUM(Quantity * Price) AS revenue
FROM sales
GROUP BY City
ORDER BY revenue DESC;

-- 5. Best-selling product by units sold
SELECT Product, SUM(Quantity) AS units_sold
FROM sales
GROUP BY Product
ORDER BY units_sold DESC
LIMIT 1;

-- 6. Monthly revenue (MySQL)
SELECT DATE_FORMAT(`Date`, '%Y-%m') AS sales_month,
       SUM(Quantity * Price) AS revenue
FROM sales
GROUP BY DATE_FORMAT(`Date`, '%Y-%m')
ORDER BY sales_month;
