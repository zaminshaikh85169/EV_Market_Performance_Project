-- 1. Total monthly EV registrations by year
SELECT Year, SUM(Registrations) AS Total_Registrations
FROM monthly_registrations GROUP BY Year ORDER BY Year;

-- 2. Top 10 manufacturers in a selected year (replace 2024 if needed)
SELECT Manufacturer, SUM(Sales) AS Total_Sales
FROM manufacturer_sales WHERE Year = 2024
GROUP BY Manufacturer ORDER BY Total_Sales DESC LIMIT 10;

-- 3. Vehicle-category contribution across the available monthly dataset
SELECT Vehicle_Category, SUM(Registrations) AS Registrations
FROM monthly_registrations
GROUP BY Vehicle_Category ORDER BY Registrations DESC;

-- 4. Year-on-year registration growth
WITH annual AS (
  SELECT Year, SUM(Registrations) AS total
  FROM monthly_registrations GROUP BY Year
)
SELECT Year, total,
       LAG(total) OVER (ORDER BY Year) AS previous_year,
       ROUND(100.0 * (total - LAG(total) OVER (ORDER BY Year)) /
             NULLIF(LAG(total) OVER (ORDER BY Year), 0), 2) AS yoy_growth_pct
FROM annual ORDER BY Year;

-- 5. Manufacturer market share within the selected year
WITH maker AS (
  SELECT Manufacturer, SUM(Sales) AS sales
  FROM manufacturer_sales WHERE Year = 2024 GROUP BY Manufacturer
)
SELECT Manufacturer, sales,
       ROUND(100.0 * sales / NULLIF((SELECT SUM(sales) FROM maker), 0), 2) AS market_share_pct
FROM maker ORDER BY sales DESC;

-- 6. State charging infrastructure
SELECT State, Operational_Charging_Stations
FROM charging_infrastructure
ORDER BY Operational_Charging_Stations DESC;

-- 7. Manufacturer locations by state
SELECT State, COUNT(DISTINCT Manufacturer) AS Listed_Makers
FROM manufacturer_locations GROUP BY State ORDER BY Listed_Makers DESC;

-- 8. State infrastructure + listed maker presence (left join)
WITH makers AS (
  SELECT State, COUNT(DISTINCT Manufacturer) AS Listed_Makers
  FROM manufacturer_locations GROUP BY State
)
SELECT c.State, c.Operational_Charging_Stations,
       COALESCE(m.Listed_Makers, 0) AS Listed_Makers
FROM charging_infrastructure c LEFT JOIN makers m ON c.State = m.State
ORDER BY c.Operational_Charging_Stations DESC;
