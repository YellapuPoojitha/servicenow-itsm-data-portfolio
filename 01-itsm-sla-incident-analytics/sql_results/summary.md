### q01_sla_by_priority

| priority      |   incidents |   avg_resolution_hrs |   sla_met_pct |
|:--------------|------------:|---------------------:|--------------:|
| P1 - Critical |         388 |                  3.1 |          72.2 |
| P2 - High     |        1656 |                  6.6 |          71.7 |
| P3 - Moderate |        5037 |                 20   |          71.2 |
| P4 - Low      |        2919 |                 59.9 |          71.9 |

### q02_sla_by_category_worst_first

| category       |   incidents |   sla_met_pct |   avg_hrs |
|:---------------|------------:|--------------:|----------:|
| Database       |         560 |          63.4 |      33.3 |
| Access Request |        2772 |          65   |      34.8 |
| Email          |         991 |          65.3 |      32.7 |
| Hardware       |        1191 |          65.5 |      32.7 |
| Software       |        1619 |          65.5 |      33.3 |
| Network        |        1040 |          66.5 |      33.7 |
| Password Reset |        1827 |          99.5 |       6.8 |

### q03_reassignment_impact

|   reassignments_capped_3 |   incidents |   sla_met_pct |   avg_hrs |
|-------------------------:|------------:|--------------:|----------:|
|                        0 |        5443 |          76.9 |      24.9 |
|                        1 |        3314 |          67.5 |      31.6 |
|                        2 |        1022 |          61.1 |      38   |
|                        3 |         221 |          48.9 |      40.9 |

### q04_monthly_volume_and_sla_trend

| month   |   incidents |   sla_pct |   sla_3m_moving_avg |
|:--------|------------:|----------:|--------------------:|
| 2025-01 |         791 |      72.2 |                72.2 |
| 2025-02 |         794 |      72.2 |                72.2 |
| 2025-03 |         858 |      71.3 |                71.9 |
| 2025-04 |         814 |      71.9 |                71.8 |
| 2025-05 |         843 |      73.1 |                72.1 |
| 2025-06 |         823 |      71.6 |                72.2 |
| 2025-07 |         849 |      72.4 |                72.4 |
| 2025-08 |         815 |      70.1 |                71.4 |
| 2025-09 |         833 |      70.2 |                70.9 |
| 2025-10 |         873 |      71.6 |                70.6 |
| 2025-11 |         830 |      71.4 |                71.1 |
| 2025-12 |         877 |      70.5 |                71.2 |

### q05_busiest_hours

|   hour_of_day |   incidents |
|--------------:|------------:|
|            13 |         472 |
|            16 |         471 |
|            23 |         437 |
|            15 |         431 |
|            11 |         430 |

### q06_csat_vs_sla

| sla_status   |   surveys |   avg_csat |
|:-------------|----------:|-----------:|
| SLA Breached |      1308 |       3.88 |
| SLA Met      |      3296 |       3.86 |

### q07_top_breaching_group_category

| assignment_group    | category       |   breaches |
|:--------------------|:---------------|-----------:|
| IAM Support         | Access Request |        971 |
| Application Support | Software       |        558 |
| Infrastructure      | Hardware       |        411 |
| Infrastructure      | Network        |        348 |
| Application Support | Email          |        344 |

### q08_weekday_vs_weekend_volume

| day_type   |   incidents |
|:-----------|------------:|
| Weekday    |        7072 |
| Weekend    |        2928 |
