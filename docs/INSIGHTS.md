# Extended Loan Default Analysis

## Purpose and scope

This document records additional exploratory findings calculated from the original `Loan_default.csv`. They extend the three-page Power BI report and do not replace its original findings.

- Source rows: 255,347; fields: 19; unique LoanID values: 255,347.
- Date coverage: 1 January 2013 to 31 December 2018.
- Default definition: `Default = 1`.
- Defaults: 29,653; overall default rate: 11.61%.

These are descriptive group comparisons, not causal effects.

## Additional findings

### 1. Default rate by age

| Age group | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| 18-25 | 39,016 | 8,100 | 20.76% |
| 26-35 | 49,408 | 7,944 | 16.08% |
| 36-45 | 49,220 | 5,684 | 11.55% |
| 46-55 | 49,148 | 4,153 | 8.45% |
| 56-65 | 49,063 | 2,875 | 5.86% |
| 66+ | 19,492 | 897 | 4.60% |

The observed rate declines across the defined age bands. The 18-25 group has the highest rate, while the 66+ group has the lowest.

### 2. Default rate by interest-rate band

| Interest-rate band | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| <=5% | 33,292 | 2,005 | 6.02% |
| 5-10% | 55,659 | 4,278 | 7.69% |
| 10-15% | 55,934 | 5,899 | 10.55% |
| 15-20% | 54,978 | 7,584 | 13.79% |
| >20% | 55,484 | 9,887 | 17.82% |

The rate rises across the selected interest-rate bands. This cannot establish whether rates contribute to default or are assigned in response to underlying borrower risk.

### 3. Default rate by employment duration

| Months employed | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| 0-12 months | 27,668 | 4,678 | 16.91% |
| 13-36 months | 50,894 | 7,581 | 14.90% |
| 37-60 months | 51,203 | 6,197 | 12.10% |
| 61+ months | 125,582 | 11,197 | 8.92% |

The observed rate decreases as the employment-duration band increases. The 61+ month group has the largest loan count, so counts should not be compared without considering group size.

### 4. Default rate by debt-to-income ratio

| DTI band | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| <=0.20 | 33,513 | 3,473 | 10.36% |
| 0.21-0.30 | 31,735 | 3,482 | 10.97% |
| 0.31-0.40 | 32,121 | 3,647 | 11.35% |
| 0.41-0.50 | 31,849 | 3,732 | 11.72% |
| >0.50 | 126,129 | 15,319 | 12.15% |

The rate increases gradually across the chosen DTI bands. More than half of all loans fall in the >0.50 band.

### 5. Co-signer and mortgage status

| Segment | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| No co-signer | 127,646 | 16,423 | 12.87% |
| Has co-signer | 127,701 | 13,230 | 10.36% |
| No mortgage | 127,670 | 15,761 | 12.35% |
| Has mortgage | 127,677 | 13,892 | 10.88% |

Loans without a co-signer and loans without a mortgage have higher observed rates in this dataset. These associations do not show that changing either characteristic would independently change risk.

### 6. Annual default rate

| Year | Loans | Defaults | Default rate |
|---|---:|---:|---:|
| 2013 | 42,785 | 4,973 | 11.62% |
| 2014 | 42,122 | 4,845 | 11.50% |
| 2015 | 42,521 | 4,976 | 11.70% |
| 2016 | 42,705 | 5,017 | 11.75% |
| 2017 | 42,377 | 4,875 | 11.50% |
| 2018 | 42,837 | 4,967 | 11.60% |

The annual rate stays within a narrow range of 11.50%-11.75% over the six years.

## Methodology

- Loaded the original CSV containing 255,347 records.
- Parsed `Loan Date (DD/MM/YYYY)` using month/day/year (`%m/%d/%Y`) because values such as `10/15/2018` cannot be day/month/year. Parsed range: 2013-01-01 to 2018-12-31.
- Calculated default rate as `SUM(Default) / COUNT(LoanID)` within each group.
- Exploratory bands: age (18-25, 26-35, 36-45, 46-55, 56-65, 66+); interest rate (<=5%, 5-10%, 10-15%, 15-20%, >20%); employment duration (0-12, 13-36, 37-60, 61+ months); DTI (<=0.20, 0.21-0.30, 0.31-0.40, 0.41-0.50, >0.50).
- Percentages are rounded to two decimal places.

## Limitations

1. These are univariate comparisons and do not control for interactions or confounding variables.
2. Currency, income period, and the unit/convention for every financial field are not established. Values are reported in source units.
3. The date-column name says DD/MM/YYYY, but its values were parsed as MM/DD/YYYY. Confirm the source convention before production use.
4. This is not a validated credit-scoring model and must not be used to approve or reject real applicants.
5. Band boundaries are analyst-defined and different boundaries may change the results.

## Reproducibility

See [`../analysis/additional_analysis.sql`](../analysis/additional_analysis.sql) for MySQL queries. They assume a table named `loan_default` and field names documented in [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).
