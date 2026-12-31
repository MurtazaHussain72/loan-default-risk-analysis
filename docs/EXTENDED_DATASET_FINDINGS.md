# Extended Dataset Findings

This document records additional descriptive analysis performed on the project's source CSV, separate from the findings shown in the original Power BI dashboard.

## Scope and method

- **Input:** `Loan_default.csv`
- **Rows analyzed:** 255,347
- **Columns:** 19
- **Unique loan IDs:** 255,347
- **Default records:** 29,653
- **Overall default rate:** 11.61%
- **Loan date coverage:** 1 January 2013 to 31 December 2018
- **Default field:** `0` = non-default, `1` = default
- **Date parsing:** The source column is named `Loan Date (DD/MM/YYYY)`, but the values were successfully parsed as **MM/DD/YYYY**. For example, `10/15/2018` is valid as October 15, not day 10/month 15. The source column name should therefore be treated as misleading.

Default rate is calculated as:

```text
Default rate = Number of records where Default = 1 / Total loan records
```

The segment boundaries below were created for this exploratory analysis. They are not asserted to be official lender risk bands.

## Key findings

### 1. Default rate varies substantially by age group

| Age group | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| 18–25 | 39,016 | 8,100 | 20.76% |
| 26–35 | 49,408 | 7,944 | 16.08% |
| 36–45 | 49,220 | 5,684 | 11.55% |
| 46–55 | 49,148 | 4,153 | 8.45% |
| 56–65 | 49,063 | 2,875 | 5.86% |
| 66+ | 19,492 | 897 | 4.60% |

The 18–25 group has the highest observed default rate (20.76%), while the 66+ group has the lowest (4.60%). The pattern is progressively lower across the defined age bands. This is an association in this dataset and does not establish age as a cause of default.

**Grouping used:** 18–25, 26–35, 36–45, 46–55, 56–65, and 66+.

### 2. Higher interest-rate bands have higher observed default rates

| Interest-rate band | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| ≤5% | 33,292 | 2,005 | 6.02% |
| >5% to 10% | 55,659 | 4,278 | 7.69% |
| >10% to 15% | 55,934 | 5,899 | 10.55% |
| >15% to 20% | 54,978 | 7,584 | 13.79% |
| >20% | 55,484 | 9,887 | 17.82% |

The observed default rate rises across the interest-rate bands, from 6.02% in the lowest band to 17.82% in the highest. This is a descriptive relationship; the data does not establish why interest rates differ or whether the rate itself drives default.

**Grouping used:** ≤5%, >5–10%, >10–15%, >15–20%, and >20%.

### 3. Shorter employment history is associated with higher default rates

| Months employed | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| 0–12 | 27,668 | 4,678 | 16.91% |
| 13–36 | 50,894 | 7,581 | 14.90% |
| 37–60 | 51,203 | 6,197 | 12.10% |
| 61+ | 125,582 | 11,197 | 8.92% |

The 0–12 month group has the highest observed default rate (16.91%). The rate decreases across the longer employment-duration bands.

**Grouping used:** 0–12, 13–36, 37–60, and 61+ months.

### 4. Employment type shows a difference in default rates

| Employment type | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| Full-time | 63,656 | 6,024 | 9.46% |
| Part-time | 64,161 | 7,677 | 11.97% |
| Self-employed | 63,706 | 7,302 | 11.46% |
| Unemployed | 63,824 | 8,650 | 13.55% |

Unemployed applicants have the highest observed default rate (13.55%), while full-time applicants have the lowest (9.46%) among these categories.

### 5. Co-signer presence is associated with a lower observed default rate

| Co-signer | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| No | 127,646 | 16,423 | 12.87% |
| Yes | 127,701 | 13,230 | 10.36% |

The observed rate is 2.51 percentage points lower for records with a co-signer. This comparison is not adjusted for other borrower or loan characteristics and should not be interpreted as a causal effect.

### 6. Default rates by year are relatively stable

| Year | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| 2013 | 42,785 | 4,973 | 11.62% |
| 2014 | 42,122 | 4,845 | 11.50% |
| 2015 | 42,521 | 4,976 | 11.70% |
| 2016 | 42,705 | 5,017 | 11.75% |
| 2017 | 42,377 | 4,875 | 11.50% |
| 2018 | 42,837 | 4,967 | 11.60% |

Across the six calendar years, the observed default rate remains within a narrow range of 11.50% to 11.75%. The data does not show a strong year-to-year shift in the overall rate.

### 7. Other segment comparisons

| Dimension | Highest observed rate | Lowest observed rate |
|---|---|---|
| Credit score band | Below 500: 12.77% | 700+: 10.21% |
| DTI band | >0.50: 12.15% | ≤0.20: 10.36% |
| Loan purpose | Business: 12.33% | Home: 10.23% |
| Education | High School: 12.88% | PhD: 10.59% |
| Mortgage | No: 12.35% | Yes: 10.88% |
| Dependents | No: 12.72% | Yes: 10.50% |

Credit score, DTI, loan purpose, education, mortgage status, and dependents show smaller differences than the age and interest-rate groupings in the comparisons above. These are unadjusted segment rates.

## Numeric profile: default vs non-default records

| Metric | Non-default (0) average | Default (1) average |
|---|---:|---:|
| Age | 44.41 | 36.56 |
| Income | 83,899.17 | 71,844.72 |
| Loan amount | 125,353.66 | 144,515.31 |
| Credit score | 576.23 | 559.29 |
| Months employed | 60.76 | 50.24 |
| Interest rate | 13.18 | 15.90 |
| DTI ratio | 0.50 | 0.51 |

In this dataset, default records have lower average income and employment duration, and higher average loan amount and interest rate. These are differences in group averages, not evidence that any one variable independently predicts default.

## Recommended dashboard or portfolio additions

The following additions could make the existing report more useful for investigation:

1. **Age risk profile:** default rate and loan count by age band.
2. **Interest-rate risk profile:** default rate by interest-rate band, with loan count shown alongside the rate.
3. **Employment stability:** default rate by months-employed band.
4. **Co-signer comparison:** default rate split by co-signer status.
5. **Yearly stability view:** annual default rate with annual loan volume for context.

Always show the number of loans alongside a rate so that users can judge the size of each segment.

## Limitations and interpretation

- This is descriptive analysis of the supplied CSV, not a predictive model or underwriting recommendation.
- Segment rates are unadjusted. Differences may reflect interactions with other variables.
- The age, interest-rate, employment-duration, credit-score, and DTI bands are analyst-defined for this analysis.
- No currency, income period, or interest-rate convention is specified in the inspected columns; numeric amounts and rates are therefore presented without adding an unsupported unit interpretation.
- The date column's label says DD/MM/YYYY, but its values were parsed as MM/DD/YYYY. Confirm the original data dictionary/provider definition before using the field in a production process.
- The dataset's representativeness and collection methodology are not established by this analysis.

## Reproducibility

The findings were calculated from the 255,347 rows in `Loan_default.csv` using pandas. Default rate was calculated as the mean of the binary `Default` field within each group. Counts in each table are record counts, and each loan ID was unique in the analyzed file.

