-- Q1. Monthly revenue and month-over-month growth (delivered orders only)
-- name: q01_monthly_revenue_mom
WITH monthly AS (
  SELECT strftime('%Y-%m', o.order_date) AS month, SUM(oi.quantity*oi.unit_price) AS revenue, COUNT(DISTINCT o.order_id) AS orders
  FROM orders o JOIN order_items oi ON oi.order_id=o.order_id
  WHERE o.status='Delivered' GROUP BY 1)
SELECT month, revenue, orders,
       ROUND(100.0*(revenue-LAG(revenue) OVER (ORDER BY month))/LAG(revenue) OVER (ORDER BY month),1) AS mom_growth_pct,
       SUM(revenue) OVER (ORDER BY month) AS running_revenue
FROM monthly ORDER BY month;

-- Q2. Revenue, units and revenue share by category
-- name: q02_category_performance
SELECT p.category, SUM(oi.quantity*oi.unit_price) AS revenue, SUM(oi.quantity) AS units,
       ROUND(100.0*SUM(oi.quantity*oi.unit_price)/SUM(SUM(oi.quantity*oi.unit_price)) OVER (),1) AS revenue_share_pct
FROM order_items oi JOIN products p ON p.product_id=oi.product_id JOIN orders o ON o.order_id=oi.order_id
WHERE o.status='Delivered' GROUP BY p.category ORDER BY revenue DESC;

-- Q3. Top 10 customers by lifetime value with rank
-- name: q03_top_customers
SELECT customer_id, ltv, orders, RANK() OVER (ORDER BY ltv DESC) AS rnk FROM (
  SELECT o.customer_id, SUM(oi.quantity*oi.unit_price) AS ltv, COUNT(DISTINCT o.order_id) AS orders
  FROM orders o JOIN order_items oi ON oi.order_id=o.order_id WHERE o.status='Delivered' GROUP BY o.customer_id)
ORDER BY ltv DESC LIMIT 10;

-- Q4. RFM segmentation (reference date = 2025-12-31)
-- name: q04_rfm_segments
WITH base AS (
  SELECT o.customer_id, CAST(julianday('2025-12-31')-julianday(MAX(o.order_date)) AS INT) AS recency_days,
         COUNT(DISTINCT o.order_id) AS frequency, SUM(oi.quantity*oi.unit_price) AS monetary
  FROM orders o JOIN order_items oi ON oi.order_id=o.order_id WHERE o.status='Delivered' GROUP BY o.customer_id),
scored AS (
  SELECT *, NTILE(4) OVER (ORDER BY recency_days DESC) AS r, NTILE(4) OVER (ORDER BY frequency) AS f, NTILE(4) OVER (ORDER BY monetary) AS m FROM base),
seg AS (
  SELECT *, CASE WHEN r>=3 AND f>=3 AND m>=3 THEN 'Champions'
                 WHEN r>=3 AND f>=2 THEN 'Loyal'
                 WHEN r<=2 AND f>=3 THEN 'At Risk'
                 WHEN r<=1 THEN 'Lost' ELSE 'Potential' END AS segment FROM scored)
SELECT segment, COUNT(*) AS customers, ROUND(AVG(monetary)) AS avg_spend, ROUND(AVG(frequency),1) AS avg_orders, ROUND(AVG(recency_days)) AS avg_recency_days
FROM seg GROUP BY segment ORDER BY avg_spend DESC;

-- Q5. Monthly cohort retention (cohort = month of first order)
-- name: q05_cohort_retention
WITH first_order AS (SELECT customer_id, MIN(strftime('%Y-%m',order_date)) AS cohort FROM orders GROUP BY customer_id),
activity AS (SELECT DISTINCT o.customer_id, f.cohort,
   (CAST(strftime('%Y',o.order_date) AS INT)*12+CAST(strftime('%m',o.order_date) AS INT)) -
   (CAST(substr(f.cohort,1,4) AS INT)*12+CAST(substr(f.cohort,6,2) AS INT)) AS month_n
   FROM orders o JOIN first_order f ON f.customer_id=o.customer_id),
sizes AS (SELECT cohort, COUNT(*) AS cohort_size FROM first_order GROUP BY cohort)
SELECT a.cohort, s.cohort_size,
  ROUND(100.0*SUM(a.month_n=1)/s.cohort_size,1) AS m1_pct, ROUND(100.0*SUM(a.month_n=2)/s.cohort_size,1) AS m2_pct,
  ROUND(100.0*SUM(a.month_n=3)/s.cohort_size,1) AS m3_pct, ROUND(100.0*SUM(a.month_n=6)/s.cohort_size,1) AS m6_pct
FROM activity a JOIN sizes s ON s.cohort=a.cohort WHERE a.cohort<='2025-06' GROUP BY a.cohort ORDER BY a.cohort;

-- Q6. Repeat purchase rate by acquisition channel
-- name: q06_repeat_rate_by_channel
WITH c AS (SELECT cu.channel, cu.customer_id, COUNT(o.order_id) AS n FROM customers cu JOIN orders o ON o.customer_id=cu.customer_id WHERE o.status='Delivered' GROUP BY 1,2)
SELECT channel, COUNT(*) AS buyers, SUM(n>=2) AS repeat_buyers, ROUND(100.0*SUM(n>=2)/COUNT(*),1) AS repeat_rate_pct, ROUND(AVG(n),2) AS avg_orders FROM c GROUP BY channel ORDER BY repeat_rate_pct DESC;

-- Q7. Cancellation and return rate by category
-- name: q07_cancel_return_by_category
SELECT p.category, COUNT(DISTINCT o.order_id) AS orders,
  ROUND(100.0*COUNT(DISTINCT CASE WHEN o.status='Cancelled' THEN o.order_id END)/COUNT(DISTINCT o.order_id),1) AS cancel_pct,
  ROUND(100.0*COUNT(DISTINCT CASE WHEN o.status='Returned' THEN o.order_id END)/COUNT(DISTINCT o.order_id),1) AS return_pct
FROM orders o JOIN order_items oi ON oi.order_id=o.order_id JOIN products p ON p.product_id=oi.product_id GROUP BY p.category ORDER BY return_pct DESC;

-- Q8. Top 3 products in each category (window function + CTE)
-- name: q08_top3_products_per_category
WITH pr AS (SELECT p.category, p.product_name, SUM(oi.quantity*oi.unit_price) AS revenue FROM order_items oi JOIN products p ON p.product_id=oi.product_id JOIN orders o ON o.order_id=oi.order_id WHERE o.status='Delivered' GROUP BY 1,2),
rk AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) AS rn FROM pr)
SELECT category, product_name, revenue, rn FROM rk WHERE rn<=3 ORDER BY category, rn;

-- Q9. Customers who bought once and never again after 90 days (churn candidates)
-- name: q09_one_time_lapsed_customers
SELECT COUNT(*) AS lapsed_one_time_customers FROM (
  SELECT customer_id FROM orders WHERE status='Delivered' GROUP BY customer_id
  HAVING COUNT(*)=1 AND julianday('2025-12-31')-julianday(MAX(order_date))>90);
