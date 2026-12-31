-- Extended descriptive analysis for the Loan Default dataset
-- Assumed table: loan_default. Default: 0 = non-default, 1 = default.
-- Descriptive associations only; these queries do not establish causality.

-- 1. Overall baseline
SELECT COUNT(*) AS total_loans, SUM(`Default`) AS total_defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default;

-- 2. Default rate by age band
SELECT CASE
         WHEN Age <= 25 THEN '18-25' WHEN Age <= 35 THEN '26-35'
         WHEN Age <= 45 THEN '36-45' WHEN Age <= 55 THEN '46-55'
         WHEN Age <= 65 THEN '56-65' ELSE '66+'
       END AS age_band,
       COUNT(*) AS loans, SUM(`Default`) AS defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default
GROUP BY age_band
ORDER BY MIN(Age);

-- 3. Default rate by interest-rate band
SELECT CASE
         WHEN InterestRate <= 5 THEN '<=5%' WHEN InterestRate <= 10 THEN '5-10%'
         WHEN InterestRate <= 15 THEN '10-15%' WHEN InterestRate <= 20 THEN '15-20%'
         ELSE '>20%'
       END AS interest_band,
       COUNT(*) AS loans, SUM(`Default`) AS defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default
GROUP BY interest_band
ORDER BY MIN(InterestRate);

-- 4. Default rate by employment duration
SELECT CASE
         WHEN MonthsEmployed <= 12 THEN '0-12 months'
         WHEN MonthsEmployed <= 36 THEN '13-36 months'
         WHEN MonthsEmployed <= 60 THEN '37-60 months'
         ELSE '61+ months'
       END AS employment_duration_band,
       COUNT(*) AS loans, SUM(`Default`) AS defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default
GROUP BY employment_duration_band
ORDER BY MIN(MonthsEmployed);

-- 5. Default rate by DTI band
SELECT CASE
         WHEN DTIRatio <= 0.20 THEN '<=0.20'
         WHEN DTIRatio <= 0.30 THEN '0.21-0.30'
         WHEN DTIRatio <= 0.40 THEN '0.31-0.40'
         WHEN DTIRatio <= 0.50 THEN '0.41-0.50'
         ELSE '>0.50'
       END AS dti_band,
       COUNT(*) AS loans, SUM(`Default`) AS defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default
GROUP BY dti_band
ORDER BY MIN(DTIRatio);

-- 6. Co-signer and mortgage status
SELECT 'Co-signer' AS segment_type, HasCoSigner AS segment,
       COUNT(*) AS loans, SUM(`Default`) AS defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default
GROUP BY HasCoSigner
UNION ALL
SELECT 'Mortgage', HasMortgage, COUNT(*), SUM(`Default`),
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2)
FROM loan_default
GROUP BY HasMortgage
ORDER BY segment_type, segment;

-- 7. Annual default rate
-- CSV date values parsed as MM/DD/YYYY; verify source convention first.
SELECT YEAR(STR_TO_DATE(`Loan Date (DD/MM/YYYY)`, '%m/%d/%Y')) AS loan_year,
       COUNT(*) AS loans, SUM(`Default`) AS defaults,
       ROUND(100.0 * SUM(`Default`) / COUNT(*), 2) AS default_rate_pct
FROM loan_default
GROUP BY loan_year
ORDER BY loan_year;
