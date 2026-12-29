# ServiceNow & ITSM Data Portfolio

**Yellapu Poojitha** | ServiceNow Certified System Administrator (CSA) | ITSM & Access Management | SQL, Excel, Python (basic)
Visakhapatnam, India | yellapupoojitha0919@gmail.com | [LinkedIn](https://www.linkedin.com/in/poojitha-yellapu-57a4a3197)

Three analytics projects that apply Excel and SQL to the kind of data I work with every day: IT tickets, access requests and SLAs.

| # | Project | Tools | Key finding |
|---|---|---|---|
| 1 | [IT Service Desk SLA & Incident Analytics](01-itsm-sla-incident-analytics) | Excel, SQL | SLA drops from 76.9% to 48.9% as reassignments rise |
| 2 | [Employee Attrition & Retention Analytics](02-employee-attrition-excel) | Excel | Overtime nearly doubles attrition (38.2% vs 16.8%) |
| 3 | [E-commerce RFM Segmentation & Cohort Retention](03-ecommerce-rfm-cohort-sql) | SQL | Electronics is 60% of revenue; 490 high-value customers are At Risk |

## Important: about the data
All datasets are **synthetic**, generated for practice by [`scripts/generate_data.py`](scripts/generate_data.py) with fixed random seeds. They are not real company or client data (including my employer's and its clients'). Findings describe these datasets only; the value of the projects is the method, which applies unchanged to real data.

## Repository structure
```
servicenow-itsm-data-portfolio/
|-- 01-itsm-sla-incident-analytics/   Excel workbook, SQL queries, results, charts
|-- 02-employee-attrition-excel/      Excel workbook (live formulas), data, charts
|-- 03-ecommerce-rfm-cohort-sql/      Schema, 9 SQL queries, results, charts
|-- scripts/generate_data.py          Recreates all datasets
|-- requirements.txt
```

## How to run
```
pip install -r requirements.txt
python scripts/generate_data.py                      # optional: regenerate the data
python 01-itsm-sla-incident-analytics/run_itsm_sql.py
python 03-ecommerce-rfm-cohort-sql/run_sql.py
```
The Excel files open directly in Excel or LibreOffice; every number on the dashboard sheets is a live formula on the Data sheet.

## Skills demonstrated
- **ITSM domain:** incident priority, SLA targets, assignment groups, reassignment, categories, CSAT
- **Excel:** COUNTIFS, SUMIFS, AVERAGEIFS, MEDIAN, IF, helper columns, PivotTables, charts, conditional formatting
- **SQL:** JOINs, GROUP BY / HAVING, CASE, CTEs, window functions (LAG, RANK, NTILE, ROW_NUMBER, running totals, moving averages), cohort analysis
- **Analysis habits:** validating data, cross-checking results, reporting what the data does and does not show
