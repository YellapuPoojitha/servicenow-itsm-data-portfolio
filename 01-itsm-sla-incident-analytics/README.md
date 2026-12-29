# Project 1: IT Service Desk SLA & Incident Analytics (Excel + SQL)

## Business problem
A service desk resolves thousands of incidents. Management needs to know: **how often do we meet SLA, where do we breach, and what causes the breaches?** This mirrors incident reporting in ServiceNow.

## Dataset (`data/itsm_incidents.csv`)
10,000 **synthetic** incidents opened during 2025.

| Column | Meaning |
|---|---|
| incident_id | Unique ticket number (INC1000000...) |
| opened_at / resolved_at | Timestamps |
| priority | P1 Critical, P2 High, P3 Moderate, P4 Low |
| category | Access Request, Software, Hardware, Network, Email, Password Reset, Database |
| assignment_group | IAM Support, Application Support, Infrastructure, DBA Team |
| channel | Portal, Email, Phone, Chat |
| reassignment_count | Times the ticket was moved between groups |
| sla_target_hrs | P1 4h, P2 8h, P3 24h, P4 72h |
| csat | Customer score 1 to 5 (blank when no survey answered) |

## Method
1. **Validate:** check blanks (CSAT blanks are normal), unique incident IDs, valid dates.
2. **Calculate:** resolution hours = (resolved - opened) x 24; SLA Met if resolution hours <= target.
3. **Excel:** helper columns, then COUNTIFS / AVERAGEIFS tables by priority, category, group, channel and month, with charts.
   - `=ROUND((C2-B2)*24,2)` resolution hours
   - `=IF(K2<=I2,"Met","Breached")` SLA status
   - `=COUNTIFS(Data!D:D,A13,Data!L:L,"Met")/COUNTIF(Data!D:D,A13)` SLA % by priority
4. **SQL (`itsm_queries.sql`, 8 queries):** SLA by priority/category, reassignment impact, 3-month moving average, busiest hours, CSAT vs SLA, top breaching group and category.

## Results
![SLA by reassignments](images/sla_by_reassignments.png)
![SLA by category](images/sla_by_category.png)

- Overall SLA compliance **71.6%**; average resolution **28.8 hours**, median **16.0 hours**.
- **Reassignments hurt:** 0 = 76.9%, 1 = 67.5%, 2 = 61.1%, 3+ = **48.9%**. 45.6% of incidents were reassigned at least once.
- Password Reset reaches **99.5%** SLA; other categories sit at about 63 to 67% (Database lowest at 63.4%).
- Largest breach pool: IAM Support / Access Request (971 breaches).
- Volume peaks between roughly 11:00 and 16:00, and about 29% of tickets arrive at weekends.
- CSAT shows **no clear link** with SLA status in this data (3.86 vs 3.88), so no such claim is made.

## Recommendations
1. Improve first-time routing (assignment rules, better catalogue forms) to cut reassignments.
2. Add automated approval reminders for Access Requests.
3. Review weekend and midday staffing.

## Files
| File | Purpose |
|---|---|
| `ITSM_SLA_Analysis.xlsx` | Dashboard sheet (live formulas, charts) + Data sheet |
| `itsm_queries.sql` | The 8 SQL queries |
| `run_itsm_sql.py` | Loads the CSV into SQLite and writes `sql_results/` |
| `build_excel.py` | Script that built the workbook |
| `sql_results/` | Query outputs (CSV) and `summary.md` |
| `images/` | Charts used above |

Run: `python run_itsm_sql.py`
