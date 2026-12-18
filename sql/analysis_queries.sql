-- PostgreSQL examples. Load source data into a table named city_day.
-- Use DATE for date and a numeric type for AQI.

-- 1. City-level AQI performance
SELECT city, ROUND(AVG(aqi)::numeric,2) AS avg_aqi, COUNT(aqi) AS observations
FROM city_day GROUP BY city ORDER BY avg_aqi DESC;

-- 2. Monthly AQI trend
SELECT DATE_TRUNC('month',date)::date AS month, ROUND(AVG(aqi)::numeric,2) AS avg_aqi
FROM city_day WHERE aqi IS NOT NULL GROUP BY 1 ORDER BY 1;

-- 3. AQI bucket distribution
SELECT aqi_bucket,COUNT(*) AS records FROM city_day
GROUP BY aqi_bucket ORDER BY records DESC;

-- 4. Seasonal comparison
SELECT CASE
 WHEN EXTRACT(MONTH FROM date) IN (12,1,2) THEN 'Winter'
 WHEN EXTRACT(MONTH FROM date) IN (3,4,5) THEN 'Summer'
 WHEN EXTRACT(MONTH FROM date) IN (6,7,8,9) THEN 'Monsoon'
 ELSE 'Post-monsoon' END AS season,
 ROUND(AVG(aqi)::numeric,2) AS avg_aqi
FROM city_day WHERE aqi IS NOT NULL GROUP BY 1 ORDER BY avg_aqi DESC;

-- 5. Missing AQI by city
SELECT city,COUNT(*) FILTER (WHERE aqi IS NULL) AS missing_aqi,COUNT(*) AS total_rows
FROM city_day GROUP BY city ORDER BY missing_aqi DESC;
