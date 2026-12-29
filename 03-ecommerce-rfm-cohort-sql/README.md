# Project 3: E-commerce RFM Segmentation & Cohort Retention (SQL)

## Business problem
An online shop wants to know **which customers and products drive revenue and whether customers come back**.

## Dataset (`data/`)
Four **synthetic** tables: `customers` (2,000), `products` (60), `orders` (6,043), `order_items` (about 12,000), Jan 2024 to Dec 2025.
`customers 1-to-many orders 1-to-many order_items many-to-1 products`. Revenue = quantity x unit_price, counting **Delivered** orders only.

## Method (`queries.sql`, 9 queries)
| Query | Technique |
|---|---|
| Q1 Monthly revenue and MoM growth | CTE, `LAG()`, running total |
| Q2 Category revenue share | `SUM(SUM()) OVER ()` |
| Q3 Top 10 customers by lifetime value | subquery, `RANK()` |
| Q4 RFM segmentation | `NTILE(4)`, `CASE` |
| Q5 Monthly cohort retention | cohort CTE, month index |
| Q6 Repeat purchase rate by acquisition channel | conditional aggregation |
| Q7 Cancellation and return rate by category | `COUNT(DISTINCT CASE ...)` |
| Q8 Top 3 products per category | `ROW_NUMBER() OVER (PARTITION BY ...)` |
| Q9 Lapsed one-time customers | `HAVING` |

**Cohort retention logic:** (1) cohort = month of a customer's first order; (2) for every order, compute months since the cohort month; (3) retention at month N = customers active in month N / cohort size.

## Results
![Revenue share](images/revenue_share_by_category.png)
![RFM segments](images/rfm_segments.png)

- **Electronics = 60.1%** of delivered revenue; Books only 2.0%.
- Referral customers repeat-buy most (**86.5%**) vs Social (76.8%).
- **RFM:** 365 Champions (avg spend 62.7k); **490 At Risk** customers (avg spend 51.5k, about 435 days since last order) are the win-back target; 304 customers bought once and have been inactive 90+ days.
- Month-1 retention is mostly 35 to 45% and falls to roughly 7 to 18% by month 6.
- Return rates are highest for Sports and Fashion (9.1%).

## Recommendations
Grow the referral programme, run win-back offers for the At Risk segment, and add a day-30 re-engagement message to improve month-1 retention.

## Run it
```
python run_sql.py     # builds ecommerce.db, runs every query, writes results/
```
For MySQL/PostgreSQL replace `strftime` with `DATE_FORMAT`/`TO_CHAR` and `julianday` differences with `DATEDIFF`/date subtraction.

## Files
`schema.sql`, `queries.sql`, `run_sql.py`, `data/*.csv`, `results/*.csv` and `summary.md`, `images/`.
