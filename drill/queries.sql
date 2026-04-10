-- =========================================
-- Apache Drill SQL Queries for IoT Dataset
-- =========================================

-- 1️⃣ Preview Data
SELECT *
FROM dfs.root.`smartmeter_10m.csv`
LIMIT 10;

-- 2️⃣ Total Record Count
SELECT COUNT(*) AS total_rows
FROM dfs.root.`smartmeter_10m.csv`;

-- 3️⃣ Hourly Average Energy Consumption
SELECT 
    hour,
    AVG(energy_consumption_kWh) AS avg_energy_kWh
FROM dfs.root.`smartmeter_10m.csv`
GROUP BY hour
ORDER BY hour;

-- 4️⃣ Daily Pattern (Day of Week)
SELECT 
    day_of_week,
    AVG(energy_consumption_kWh) AS avg_daily_energy
FROM dfs.root.`smartmeter_10m.csv`
GROUP BY day_of_week
ORDER BY day_of_week;

-- 5️⃣ Location-wise Total Energy Consumption
SELECT 
    location,
    SUM(energy_consumption_kWh) AS total_energy_kWh
FROM dfs.root.`smartmeter_10m.csv`
GROUP BY location
ORDER BY total_energy_kWh DESC;

-- 6️⃣ Peak Hour Detection
SELECT 
    hour,
    SUM(energy_consumption_kWh) AS total_energy
FROM dfs.root.`smartmeter_10m.csv`
GROUP BY hour
ORDER BY total_energy DESC
LIMIT 5;

-- 7️⃣ Environmental Impact Analysis
SELECT 
    AVG(temperature_C) AS avg_temp,
    AVG(humidity_pct) AS avg_humidity,
    AVG(energy_consumption_kWh) AS avg_energy
FROM dfs.root.`smartmeter_10m.csv`;

-- 8️⃣ Power Efficiency Analysis
SELECT 
    power_factor,
    AVG(energy_consumption_kWh) AS avg_energy
FROM dfs.root.`smartmeter_10m.csv`
GROUP BY power_factor
ORDER BY power_factor;

-- 9️⃣ High Consumption Records
SELECT *
FROM dfs.root.`smartmeter_10m.csv`
WHERE energy_consumption_kWh > 1.5
LIMIT 20;

-- 🔟 Voltage vs Energy Analysis
SELECT 
    voltage_V,
    AVG(energy_consumption_kWh) AS avg_energy
FROM dfs.root.`smartmeter_10m.csv`
GROUP BY voltage_V
ORDER BY voltage_V;
