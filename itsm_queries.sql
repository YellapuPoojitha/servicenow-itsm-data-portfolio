-- ITSM analytics queries (SQLite syntax; table: incidents loaded from data/itsm_incidents.csv)
-- Q1 name: q01_sla_by_priority
SELECT priority, COUNT(*) incidents, ROUND(AVG((julianday(resolved_at)-julianday(opened_at))*24),1) avg_resolution_hrs,
       ROUND(100.0*SUM((julianday(resolved_at)-julianday(opened_at))*24<=sla_target_hrs)/COUNT(*),1) sla_met_pct
FROM incidents GROUP BY priority ORDER BY priority;
-- Q2 name: q02_sla_by_category_worst_first
SELECT category, COUNT(*) incidents, ROUND(100.0*SUM((julianday(resolved_at)-julianday(opened_at))*24<=sla_target_hrs)/COUNT(*),1) sla_met_pct,
       ROUND(AVG((julianday(resolved_at)-julianday(opened_at))*24),1) avg_hrs
FROM incidents GROUP BY category ORDER BY sla_met_pct;
-- Q3 name: q03_reassignment_impact
SELECT MIN(reassignment_count,3) AS reassignments_capped_3, COUNT(*) incidents,
       ROUND(100.0*SUM((julianday(resolved_at)-julianday(opened_at))*24<=sla_target_hrs)/COUNT(*),1) sla_met_pct,
       ROUND(AVG((julianday(resolved_at)-julianday(opened_at))*24),1) avg_hrs
FROM incidents GROUP BY 1 ORDER BY 1;
-- Q4 name: q04_monthly_volume_and_sla_trend
WITH m AS (SELECT strftime('%Y-%m',opened_at) month, COUNT(*) incidents,
      100.0*SUM((julianday(resolved_at)-julianday(opened_at))*24<=sla_target_hrs)/COUNT(*) sla_pct FROM incidents GROUP BY 1)
SELECT month, incidents, ROUND(sla_pct,1) sla_pct, ROUND(AVG(sla_pct) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW),1) sla_3m_moving_avg FROM m ORDER BY month;
-- Q5 name: q05_busiest_hours
SELECT CAST(strftime('%H',opened_at) AS INT) hour_of_day, COUNT(*) incidents FROM incidents GROUP BY 1 ORDER BY incidents DESC LIMIT 5;
-- Q6 name: q06_csat_vs_sla
SELECT CASE WHEN (julianday(resolved_at)-julianday(opened_at))*24<=sla_target_hrs THEN 'SLA Met' ELSE 'SLA Breached' END sla_status,
       COUNT(csat) surveys, ROUND(AVG(csat),2) avg_csat FROM incidents WHERE csat IS NOT NULL GROUP BY 1;
-- Q7 name: q07_top_breaching_group_category
SELECT assignment_group, category, COUNT(*) breaches FROM incidents WHERE (julianday(resolved_at)-julianday(opened_at))*24>sla_target_hrs
GROUP BY 1,2 ORDER BY breaches DESC LIMIT 5;
-- Q8 name: q08_weekday_vs_weekend_volume
SELECT CASE WHEN strftime('%w',opened_at) IN ('0','6') THEN 'Weekend' ELSE 'Weekday' END day_type, COUNT(*) incidents FROM incidents GROUP BY 1;
