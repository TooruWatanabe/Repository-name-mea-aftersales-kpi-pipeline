-- =====================================
-- Country Record Count
-- =====================================

SELECT
    country,
    COUNT(*) AS records
FROM fact_mea_kpi
GROUP BY country
ORDER BY country;


-- =====================================
-- Dealer Count by Country
-- =====================================

SELECT
    country,
    COUNT(DISTINCT source_sheet) AS dealers
FROM fact_mea_kpi
GROUP BY country
ORDER BY country;


-- =====================================
-- KPI Category Breakdown
-- =====================================

SELECT
    category,
    COUNT(*) AS records
FROM fact_mea_kpi
GROUP BY category
ORDER BY records DESC;


-- =====================================
-- Repair Orders Comparison by Country
-- =====================================

SELECT
    country,
    SUM(value) AS total_orders
FROM fact_mea_kpi
WHERE category = 'Repair Orders'
GROUP BY country
ORDER BY total_orders DESC;


-- =====================================
-- Monthly Repair Orders Trend
-- =====================================

SELECT
    month,
    SUM(value) AS total_orders
FROM fact_mea_kpi
WHERE category = 'Repair Orders'
GROUP BY month
ORDER BY
CASE month
    WHEN 'Jan' THEN 1
    WHEN 'Feb' THEN 2
    WHEN 'Mar' THEN 3
    WHEN 'Apr' THEN 4
    WHEN 'May' THEN 5
    WHEN 'Jun' THEN 6
    WHEN 'Jul' THEN 7
    WHEN 'Aug' THEN 8
    WHEN 'Sep' THEN 9
    WHEN 'Oct' THEN 10
    WHEN 'Nov' THEN 11
    WHEN 'Dec' THEN 12
END;