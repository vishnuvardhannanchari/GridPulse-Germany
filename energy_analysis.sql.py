-- =========================================================
-- GridPulse Germany
-- Renewable Energy Waste & Grid Congestion Intelligence
-- SQL Analysis
-- =========================================================

-- 1. View sample records
SELECT *
FROM public.gridpulse_energy
LIMIT 10;


-- 2. Total number of records
SELECT COUNT(*) AS total_records
FROM public.gridpulse_energy;


-- 3. Total electricity generation
SELECT
    ROUND(SUM(total_generation_mwh)::numeric, 2)
        AS total_generation_mwh
FROM public.gridpulse_energy;


-- 4. Renewable electricity generation
SELECT
    ROUND(SUM(renewable_generation_mwh)::numeric, 2)
        AS renewable_generation_mwh
FROM public.gridpulse_energy;


-- 5. Conventional electricity generation
SELECT
    ROUND(SUM(conventional_generation_mwh)::numeric, 2)
        AS conventional_generation_mwh
FROM public.gridpulse_energy;


-- 6. Average renewable energy share
SELECT
    ROUND(AVG(renewable_share_pct)::numeric, 2)
        AS average_renewable_share_pct
FROM public.gridpulse_energy;


-- 7. Generation by energy source
SELECT
    ROUND(SUM(wind_onshore)::numeric, 2) AS wind_onshore,
    ROUND(SUM(wind_offshore)::numeric, 2) AS wind_offshore,
    ROUND(SUM(solar)::numeric, 2) AS solar,
    ROUND(SUM(hydro)::numeric, 2) AS hydro,
    ROUND(SUM(biomass)::numeric, 2) AS biomass,
    ROUND(SUM(hard_coal)::numeric, 2) AS hard_coal,
    ROUND(SUM(lignite)::numeric, 2) AS lignite,
    ROUND(SUM(natural_gas)::numeric, 2) AS natural_gas,
    ROUND(SUM(nuclear)::numeric, 2) AS nuclear
FROM public.gridpulse_energy;


-- 8. Monthly electricity generation
SELECT
    DATE_TRUNC('month', timestamp::timestamp) AS month,
    ROUND(SUM(total_generation_mwh)::numeric, 2)
        AS total_generation_mwh
FROM public.gridpulse_energy
GROUP BY month
ORDER BY month;


-- 9. Monthly renewable generation
SELECT
    DATE_TRUNC('month', timestamp::timestamp) AS month,
    ROUND(SUM(renewable_generation_mwh)::numeric, 2)
        AS renewable_generation_mwh
FROM public.gridpulse_energy
GROUP BY month
ORDER BY month;


-- 10. Monthly renewable energy share
SELECT
    DATE_TRUNC('month', timestamp::timestamp) AS month,
    ROUND(
        AVG(renewable_share_pct)::numeric,
        2
    ) AS average_renewable_share_pct
FROM public.gridpulse_energy
GROUP BY month
ORDER BY month;


-- 11. Monthly electricity consumption
SELECT
    DATE_TRUNC('month', timestamp::timestamp) AS month,
    ROUND(SUM(consumption_mwh)::numeric, 2)
        AS consumption_mwh
FROM public.gridpulse_energy
GROUP BY month
ORDER BY month;


-- 12. Renewable vs conventional generation
SELECT
    'Renewable' AS generation_type,
    ROUND(SUM(renewable_generation_mwh)::numeric, 2)
        AS generation_mwh
FROM public.gridpulse_energy

UNION ALL

SELECT
    'Conventional' AS generation_type,
    ROUND(SUM(conventional_generation_mwh)::numeric, 2)
        AS generation_mwh
FROM public.gridpulse_energy;


-- 13. Highest renewable energy share
SELECT
    timestamp,
    renewable_share_pct
FROM public.gridpulse_energy
ORDER BY renewable_share_pct DESC
LIMIT 10;


-- 14. Lowest renewable energy share
SELECT
    timestamp,
    renewable_share_pct
FROM public.gridpulse_energy
ORDER BY renewable_share_pct ASC
LIMIT 10;


-- 15. Check missing values
SELECT
    COUNT(*) AS total_records,
    COUNT(timestamp) AS valid_timestamps,
    COUNT(total_generation_mwh) AS valid_generation_records,
    COUNT(consumption_mwh) AS valid_consumption_records,
    COUNT(renewable_share_pct) AS valid_renewable_share_records
FROM public.gridpulse_energy;
