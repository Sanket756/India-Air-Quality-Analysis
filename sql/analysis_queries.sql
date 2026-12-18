-- PostgreSQL-compatible examples.
-- Import city_day.csv into a table named city_day; Date should be DATE and AQI numeric.

-- 1. City-wise average AQI (include record coverage)
SELECT city, ROUND(AVG(aqi)::numeric, 2) AS avg_aqi,
       COUNT(aqi) AS valid_aqi_days
FROM city_day
WHERE aqi IS NOT NULL
GROUP BY city
ORDER BY avg_aqi DESC;

-- 2. Seasonal AQI comparison
SELECT CASE
         WHEN EXTRACT(MONTH FROM date) IN (12, 1, 2) THEN 'Winter'
         WHEN EXTRACT(MONTH FROM date) IN (3, 4, 5) THEN 'Summer'
         WHEN EXTRACT(MONTH FROM date) IN (6, 7, 8, 9) THEN 'Monsoon'
         WHEN EXTRACT(MONTH FROM date) IN (10, 11) THEN 'Post-monsoon'
       END AS season,
       ROUND(AVG(aqi)::numeric, 2) AS avg_aqi,
       COUNT(aqi) AS valid_aqi_days
FROM city_day
WHERE aqi IS NOT NULL AND date IS NOT NULL
GROUP BY season
ORDER BY avg_aqi DESC;

-- 3. Monthly AQI trend
SELECT DATE_TRUNC('month', date)::date AS month,
       ROUND(AVG(aqi)::numeric, 2) AS avg_aqi,
       COUNT(aqi) AS valid_aqi_days
FROM city_day
WHERE aqi IS NOT NULL AND date IS NOT NULL
GROUP BY 1
ORDER BY 1;
