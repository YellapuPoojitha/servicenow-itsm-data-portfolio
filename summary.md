### Q1. Monthly revenue and month-over-month growth (delivered orders only)

| month   |   revenue |   orders |   mom_growth_pct |   running_revenue |
|:--------|----------:|---------:|-----------------:|------------------:|
| 2024-01 |   1186601 |       69 |            nan   |           1186601 |
| 2024-02 |   1551894 |      113 |             30.8 |           2738495 |
| 2024-03 |   2199784 |      148 |             41.7 |           4938279 |
| 2024-04 |   2779590 |      181 |             26.4 |           7717869 |
| 2024-05 |   2484649 |      190 |            -10.6 |          10202518 |
| 2024-06 |   2672523 |      211 |              7.6 |          12875041 |
| 2024-07 |   2959851 |      228 |             10.8 |          15834892 |
| 2024-08 |   3185975 |      235 |              7.6 |          19020867 |
| 2024-09 |   3023711 |      252 |             -5.1 |          22044578 |
| 2024-10 |   3290464 |      243 |              8.8 |          25335042 |
| 2024-11 |   2842617 |      222 |            -13.6 |          28177659 |
| 2024-12 |   3001211 |      207 |              5.6 |          31178870 |

### Q2. Revenue, units and revenue share by category

| category       |   revenue |   units |   revenue_share_pct |
|:---------------|----------:|--------:|--------------------:|
| Electronics    |  40465999 |    2489 |                60.1 |
| Sports         |  11022727 |    2474 |                16.4 |
| Home & Kitchen |   6791200 |    2458 |                10.1 |
| Fashion        |   5203943 |    2511 |                 7.7 |
| Beauty         |   2488323 |    2514 |                 3.7 |
| Books          |   1333394 |    2590 |                 2   |

### Q3. Top 10 customers by lifetime value with rank

|   customer_id |    ltv |   orders |   rnk |
|--------------:|-------:|---------:|------:|
|          1077 | 188884 |        5 |     1 |
|          1216 | 187191 |        7 |     2 |
|           281 | 183861 |        7 |     3 |
|           426 | 170278 |        6 |     4 |
|          1379 | 168128 |        5 |     5 |
|          1316 | 167108 |        6 |     6 |
|           243 | 163718 |        6 |     7 |
|           791 | 155014 |        5 |     8 |
|           873 | 150400 |        7 |     9 |
|          1310 | 148224 |        5 |    10 |

### Q4. RFM segmentation (reference date = 2025-12-31)

| segment   |   customers |   avg_spend |   avg_orders |   avg_recency_days |
|:----------|------------:|------------:|-------------:|-------------------:|
| Champions |         365 |       62693 |          3.8 |                126 |
| At Risk   |         490 |       51532 |          3.5 |                435 |
| Loyal     |         370 |       21570 |          2.4 |                117 |
| Lost      |         278 |       17578 |          1.6 |                570 |
| Potential |         447 |       14104 |          1.4 |                228 |

### Q5. Monthly cohort retention (cohort = month of first order)

| cohort   |   cohort_size |   m1_pct |   m2_pct |   m3_pct |   m6_pct |
|:---------|--------------:|---------:|---------:|---------:|---------:|
| 2024-01  |            73 |     30.1 |     31.5 |     24.7 |     13.7 |
| 2024-02  |            89 |     43.8 |     32.6 |     20.2 |      6.7 |
| 2024-03  |            96 |     38.5 |     39.6 |     28.1 |     14.6 |
| 2024-04  |            90 |     34.4 |     30   |     27.8 |     10   |
| 2024-05  |            90 |     42.2 |     33.3 |     24.4 |     13.3 |
| 2024-06  |            91 |     39.6 |     40.7 |     19.8 |     17.6 |
| 2024-07  |            73 |     42.5 |     31.5 |     30.1 |     13.7 |
| 2024-08  |            95 |     51.6 |     35.8 |     23.2 |     12.6 |
| 2024-09  |            94 |     35.1 |     34   |     18.1 |     17   |
| 2024-10  |            96 |     35.4 |     24   |     30.2 |     12.5 |
| 2024-11  |            62 |     35.5 |     29   |     24.2 |     17.7 |
| 2024-12  |            78 |     35.9 |     34.6 |     25.6 |     11.5 |

### Q6. Repeat purchase rate by acquisition channel

| channel   |   buyers |   repeat_buyers |   repeat_rate_pct |   avg_orders |
|:----------|---------:|----------------:|------------------:|-------------:|
| Referral  |      281 |             243 |              86.5 |         3.08 |
| Organic   |      670 |             541 |              80.7 |         2.56 |
| Paid Ads  |      590 |             457 |              77.5 |         2.49 |
| Social    |      409 |             314 |              76.8 |         2.49 |

### Q7. Cancellation and return rate by category

| category       |   orders |   cancel_pct |   return_pct |
|:---------------|---------:|-------------:|-------------:|
| Sports         |     1772 |          7.1 |          9.1 |
| Fashion        |     1796 |          7.9 |          9.1 |
| Electronics    |     1794 |          8.4 |          8.5 |
| Books          |     1835 |          7.7 |          8.2 |
| Home & Kitchen |     1729 |          8.8 |          7.5 |
| Beauty         |     1801 |          8.3 |          7.1 |

### Q8. Top 3 products in each category (window function + CTE)

| category    | product_name       |   revenue |   rn |
|:------------|:-------------------|----------:|-----:|
| Beauty      | Beauty Item 7      |    459696 |    1 |
| Beauty      | Beauty Item 9      |    443573 |    2 |
| Beauty      | Beauty Item 2      |    317730 |    3 |
| Books       | Books Item 7       |    228312 |    1 |
| Books       | Books Item 5       |    211768 |    2 |
| Books       | Books Item 8       |    164112 |    3 |
| Electronics | Electronics Item 7 |   5666310 |    1 |
| Electronics | Electronics Item 9 |   5551194 |    2 |
| Electronics | Electronics Item 4 |   5242465 |    3 |
| Fashion     | Fashion Item 8     |   1081647 |    1 |
| Fashion     | Fashion Item 3     |   1080200 |    2 |
| Fashion     | Fashion Item 7     |    788924 |    3 |

### Q9. Customers who bought once and never again after 90 days (churn candidates)

|   lapsed_one_time_customers |
|----------------------------:|
|                         304 |
