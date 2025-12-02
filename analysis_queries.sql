
-- Top states by average drug cases
SELECT state, AVG(drug_cases) AS avg_drug_cases
FROM drug_crime_data
GROUP BY state
ORDER BY avg_drug_cases DESC;

-- Correlation checks (example)
SELECT CORR(drug_cases, crime_rate) AS corr_cases_crime_rate FROM drug_crime_data;
