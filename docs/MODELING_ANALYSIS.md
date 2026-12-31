# Exploratory Logistic Regression: Loan Default Risk

## Objective

Explore whether borrower and loan attributes in the supplied dataset can distinguish defaulted from non-defaulted loans, and assess whether a simple logistic regression model generalizes to a later calendar year.

**This is an educational, exploratory analysis only.** It is not a validated credit-scoring system and must not be used to approve, reject, price, or otherwise make decisions about real applicants.

## Dataset and preparation

| Item | Result |
|---|---:|
| Source records | 255,347 |
| Fields | 19 |
| Unique LoanID values | 255,347 |
| Default records | 29,653 |
| Overall default rate | 11.61% |
| Date coverage | 2013-01-01 to 2018-12-31 |

- Target: `Default` (0 = non-default, 1 = default).
- Excluded `LoanID` because it is an identifier, and excluded the raw date string after extracting the year for the split.
- Numeric predictors: Age, Income, LoanAmount, CreditScore, MonthsEmployed, NumCreditLines, InterestRate, LoanTerm, DTIRatio.
- Categorical predictors: Education, EmploymentType, MaritalStatus, HasMortgage, HasDependents, LoanPurpose, HasCoSigner.
- Numeric fields were median-imputed and standardized. Categorical fields were most-frequent-imputed and one-hot encoded.
- The dataset's date-column name says `DD/MM/YYYY`, but values such as `10/15/2018` require month/day/year parsing. Dates were parsed as `%m/%d/%Y`.

## Validation design

A chronological holdout was used:

| Split | Period | Rows | Default rate |
|---|---|---:|---:|
| Training | 2013-2017 | 212,510 | 11.62% |
| Test | 2018 | 42,837 | 11.60% |

This tests performance on a later year, rather than randomly mixing observations from the same time period. The model was fit only on 2013-2017 and evaluated on 2018.

## Model performance

Model: scikit-learn LogisticRegression, default L2 regularization, maximum 2,000 iterations.

| Metric | Test result |
|---|---:|
| ROC-AUC | **0.7491** |
| Average precision (PR-AUC) | **0.3059** |
| Brier score | **0.0921** |
| Precision at threshold 0.50 | 0.5672 |
| Recall at threshold 0.50 | 0.0306 |
| F1 at threshold 0.50 | 0.0581 |
| Balanced accuracy at threshold 0.50 | 0.5138 |

The test-set default prevalence is 11.60%, which is also the no-skill baseline for average precision. The model's average precision of 0.3059 is higher than that baseline. ROC-AUC of 0.7491 indicates moderate ranking ability, not reliable individual-level decisions.

### Confusion matrix at threshold 0.50

| | Predicted non-default | Predicted default |
|---|---:|---:|
| Actual non-default | 37,754 | 116 |
| Actual default | 4,815 | 152 |

At the default 0.50 threshold, recall is only 3.06%. The model misses most defaults at this threshold. Accuracy alone would hide this problem because the dataset is imbalanced.

## Threshold trade-off

| Threshold | Precision | Recall | F1 | Test records flagged |
|---:|---:|---:|---:|---:|
| 0.10 | 20.25% | 75.04% | 0.3189 | 42.97% |
| 0.15 | 25.20% | 57.84% | 0.3511 | 26.61% |
| 0.20 | 30.27% | 42.58% | 0.3538 | 16.31% |
| 0.25 | 35.51% | 31.15% | 0.3319 | 10.17% |
| 0.30 | 40.95% | 21.72% | 0.2839 | 6.15% |
| 0.40 | 50.97% | 9.52% | 0.1605 | 2.17% |
| 0.50 | 56.72% | 3.06% | 0.0581 | 0.63% |

Threshold selection changes the balance between finding more defaults and generating more false positives. No threshold is recommended for real lending decisions. A real deployment would require a defined business objective, cost analysis, calibration, fairness and legal review, and independent validation.

## Statistical association checks

### Numeric fields

Mann-Whitney U tests compared each numeric feature's distribution between default and non-default records. With this sample size, very small differences can produce small p-values, so effect sizes and medians matter.

| Feature | Median: default | Median: non-default | Rank-biserial correlation | Result |
|---|---:|---:|---:|---|
| Age | 34 | 45 | -0.3023 | Strongest observed rank difference |
| InterestRate | 16.93 | 12.99 | 0.2365 | Notable rank difference |
| Income | 66,566 | 84,237.50 | -0.1786 | Notable rank difference |
| MonthsEmployed | 46 | 61 | -0.1755 | Notable rank difference |
| LoanAmount | 152,672 | 124,236 | 0.1562 | Notable rank difference |
| CreditScore | 553 | 577 | -0.0616 | Small rank difference |
| DTIRatio | 0.52 | 0.50 | 0.0347 | Very small rank difference |
| NumCreditLines | 3 | 2 | 0.0494 | Very small rank difference |
| LoanTerm | 36 | 36 | 0.0010 | No meaningful rank difference |

All numeric fields except LoanTerm had very small Mann-Whitney p-values in this dataset. LoanTerm was not statistically significant (p = 0.783). These are unadjusted, univariate comparisons.

### Categorical fields

Chi-square tests found evidence of association for the categorical fields, but Cramer's V effect sizes were small:

| Feature | Cramer's V |
|---|---:|
| EmploymentType | 0.0455 |
| HasCoSigner | 0.0391 |
| HasDependents | 0.0347 |
| Education | 0.0290 |
| MaritalStatus | 0.0280 |
| HasMortgage | 0.0228 |
| LoanPurpose | 0.0224 |

All reported Cramer's V values are below 0.05. Statistical significance should not be confused with a large or practically important relationship.

## Logistic regression coefficient observations

Numeric predictors were standardized before fitting. Therefore, their odds ratios correspond to a one-standard-deviation increase in the feature. Categorical odds ratios compare a category with the encoder's omitted reference category, holding the other model inputs constant.

Largest positive coefficients:

| Feature | Odds ratio |
|---|---:|
| InterestRate (per 1 SD) | 1.576 |
| EmploymentType: Unemployed vs Full-time | 1.561 |
| LoanAmount (per 1 SD) | 1.350 |
| EmploymentType: Part-time vs Full-time | 1.322 |
| EmploymentType: Self-employed vs Full-time | 1.269 |

Largest negative coefficients:

| Feature | Odds ratio |
|---|---:|
| Age (per 1 SD) | 0.556 |
| Income (per 1 SD) | 0.707 |
| MonthsEmployed (per 1 SD) | 0.713 |
| HasCoSigner: Yes vs No | 0.754 |
| HasDependents: Yes vs No | 0.791 |

These are conditional associations learned by a regularized model, not causal effects. Correlated predictors can change coefficient sizes and signs. Coefficients must not be interpreted as standalone underwriting rules.

## Interpretation

1. The model ranks 2018 observations better than a no-skill baseline, but its default-threshold recall is very low.
2. Age, interest rate, income, employment duration, and loan amount show the largest univariate numeric differences between default and non-default groups.
3. Several categorical fields have statistically detectable but small associations.
4. The annual default prevalence is stable between the training and test periods, but stable prevalence does not guarantee that predictor relationships remain stable.
5. This experiment is a baseline. It does not establish that the dataset is representative of real lending portfolios.

## Important limitations and responsible-use notes

- This dataset contains personal and financial attributes. Age and marital status may be protected or restricted characteristics under applicable lending laws. Their presence in an exploratory model does not mean they are appropriate or lawful for underwriting.
- No fairness assessment, adverse-impact analysis, calibration study, or legal review has been performed.
- No external validation or independent real-world dataset was available.
- No causal inference has been performed.
- The model's performance can be affected by synthetic or simplified patterns in the source dataset.
- Monetary units and some field conventions are not defined by the dataset documentation.
- Do not use these outputs to make or automate decisions about actual borrowers.

## Reproducibility

Install the packages listed in `analysis/requirements_modeling.txt`, then run:

```bash
python analysis/logistic_regression_analysis.py --input Loan_default.csv --output-dir analysis/output
```

The script writes:
- `analysis/output/model_metrics.json`
- `analysis/output/threshold_comparison.csv`
- `analysis/output/logistic_coefficients.csv`
- `analysis/output/numeric_significance_tests.csv`
- `analysis/output/categorical_significance_tests.csv`

The source CSV is not included in this repository. Supply the original dataset locally when running the script.
