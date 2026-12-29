# Project 2: Employee Attrition & Retention Analytics (Excel)

## Business problem
HR wants to know **which employee groups leave most**, so it can focus retention effort.

## Dataset (`data/hr_attrition.csv`)
1,500 **synthetic** employees: EmployeeID, Age, Gender, Department, JobRole, MonthlyIncome, YearsAtCompany, OverTime, JobSatisfaction (1-4), WorkLifeBalance (1-4), DistanceFromHome, Attrition (Yes/No).

## Method (all in Excel)
1. Import the CSV and check blanks and duplicate IDs.
2. Helper columns:
   - `AgeBand =IF(B2<30,"Under 30",IF(B2<40,"30-39",IF(B2<50,"40-49","50+")))`
   - `IncomeBand =IF(F2<4000,"Low (<4k)",IF(F2<8000,"Mid (4k-8k)","High (8k+)"))`
   - `AttritionFlag =IF(L2="Yes",1,0)`
3. KPIs: headcount `=COUNTA(...)`, leavers `=COUNTIF(...,"Yes")`, attrition rate = leavers / headcount.
4. Attrition by Department, OverTime, AgeBand, IncomeBand and JobSatisfaction using `COUNTIF` and `COUNTIFS`, with colour scales and charts.
5. Cross-check the formulas with a PivotTable (Rows = group, Values = % of row total).

> Note: a label that starts with `<` (such as "<30") is read by COUNTIF as an operator and returns wrong counts, so the band is named "Under 30".

## Results
![By overtime](images/attrition_by_overtime.png)
![By department](images/attrition_by_department.png)

- Overall attrition **23.2%** (348 of 1,500).
- **Overtime: 38.2% vs 16.8%** without.
- Low income band (under 4k) **29.7%** vs **15.1%** in the high band.
- Employees with satisfaction 1 or 2 leave at about **29.7%** vs 16.8% at satisfaction 4.
- Overtime combined with low satisfaction: **47.3%** attrition.

## Recommendations
Cap and monitor overtime, review pay for low-income and early-career staff, and act on low satisfaction scores in pulse surveys. (Association is not proof of cause; test changes with a pilot.)

## Files
`HR_Attrition_Analysis.xlsx` (Analysis sheet with live formulas and charts, Data sheet), `data/hr_attrition.csv`, `build_excel.py`, `images/`.
