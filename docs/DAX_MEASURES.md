# DAX Measures Reference

This document records the 13 measures and 4 calculated columns supplied for the Loan Default & Financial Risk Analysis report. Formulas are transcribed as provided, with formatting normalized.

## 1. Measures

### Loan Default & Overview

#### Average Income by Employment Type

Calculates average borrower income while retaining EmploymentType as the table grouping filter.

```dax
Average Income by Employment Type =
CALCULATE(
    AVERAGE(Loan_default[Income]),
    ALLEXCEPT('Loan_default', 'Loan_default'[EmploymentType])
)
```

#### Average Loan by Age Group

Iterates over the age groups and evaluates average loan amount for each group.

```dax
Average Loan by Age Group =
AVERAGEX(
    VALUES('Loan_Default'[Age Groups]),
    AVERAGE('Loan_Default'[LoanAmount])
)
```

#### Default Rate by Employment Type

Calculates the default-case share and scales it by 100. See the review note below regarding variable evaluation and filter context.

```dax
Default Rate by Employment Type =
VAR totalrecords = COUNTROWS(ALL('Loan_default'))
VAR defaultcases =
    COUNTROWS(
        FILTER('Loan_default', 'Loan_default'[Default] = TRUE())
    )
RETURN
    CALCULATE(
        DIVIDE(defaultcases, totalrecords),
        ALLEXCEPT('Loan_default', 'Loan_default'[EmploymentType])
    ) * 100
```

#### Default Rate by Year

Calculates the share of defaulted records within each year and expresses it as a percentage.

```dax
Default Rate by Year =
VAR totalloans =
    CALCULATE(
        COUNTROWS('Loan_default'),
        ALLEXCEPT('Loan_default', Loan_default[Year])
    )
VAR default =
    CALCULATE(
        COUNTROWS(
            FILTER('Loan_default', 'Loan_default'[Default] = TRUE())
        ),
        ALLEXCEPT('Loan_default', Loan_default[Year])
    )
RETURN
    DIVIDE(default, totalloans) * 100
```

#### Loan Amount by Purpose

Sums non-blank loan amounts. The loan-purpose category is expected to be supplied by the visual's filter context.

```dax
Loan Amount by Purpose =
SUMX(
    FILTER(
        'Loan_default',
        NOT(ISBLANK('Loan_default'[LoanAmount]))
    ),
    'Loan_default'[LoanAmount]
)
```

### Applicant Demographics & Financial Profile

#### Average Loan Amt(High Credit)

Calculates average loan amount for records classified in the High credit-score bin.

```dax
Average Loan Amt(High Credit) =
AVERAGEX(
    FILTER(
        'Loan_default',
        'Loan_default'[Credit Score Bins] = "High"
    ),
    'Loan_default'[LoanAmount]
)
```

#### Loans by Education Type

Counts rows with a non-blank LoanID. Education grouping depends on the visual's filter context.

```dax
Loans by Education Type =
COUNTROWS(
    FILTER(
        'Loan_default',
        NOT(ISBLANK('Loan_default'[LoanID]))
    )
)
```

#### Median by Credit Score Bins

Calculates the median loan amount across rows visible in the current filter context.

```dax
Median by Credit Score Bins =
MEDIANX('Loan_Default', 'Loan_Default'[LoanAmount])
```

#### Total Loan (Middle Age Adults)

Sums loan amount for records in the Middle Age Adults age group.

```dax
Total Loan (Middle Age Adults) =
SUMX(
    FILTER(
        'Loan_default',
        'Loan_default'[Age groups] = "Middle Age Adults"
    ),
    'Loan_default'[LoanAmount]
)
```

#### Total loans (Credit Bins)

Despite its name, this expression sums LoanAmount for Adults, retaining filters for Age, Age groups, CreditScore, and Credit Score Bins.

```dax
Total loans (Credit Bins) =
CALCULATE(
    SUM('Loan_default'[LoanAmount]),
    'Loan_default'[Age groups] = "Adults",
    ALLEXCEPT(
        'Loan_default',
        Loan_default[Age],
        Loan_default[Age groups],
        Loan_default[CreditScore],
        Loan_default[Credit Score Bins]
    )
)
```

### Financial Risk Metrics

#### YOY Default Loans Change

Calculates percentage change in default-record count between the latest year in the current date context and the preceding year.

```dax
YOY Default Loans Change =
DIVIDE(
    CALCULATE(
        COUNTROWS(
            FILTER('Loan_default', 'Loan_default'[Default] = TRUE())
        ),
        'Loan_default'[Year] =
            YEAR(MAX('Loan_default'[Loan_Date_DD_MM_YYYY]))
    )
    -
    CALCULATE(
        COUNTROWS(
            FILTER('Loan_default', 'Loan_default'[Default] = TRUE())
        ),
        'Loan_default'[Year] =
            YEAR(MAX('Loan_default'[Loan_Date_DD_MM_YYYY])) - 1
    ),
    CALCULATE(
        COUNTROWS(
            FILTER('Loan_default', 'Loan_default'[Default] = TRUE())
        ),
        'Loan_default'[Year] =
            YEAR(MAX('Loan_default'[Loan_Date_DD_MM_YYYY])) - 1
    ),
    0
) * 100
```

#### YOY Loan Amount Change

Calculates percentage change in summed loan amount between the latest year in the current date context and the preceding year.

```dax
YOY Loan Amount Change =
DIVIDE(
    CALCULATE(
        SUM('Loan_default'[LoanAmount]),
        'Loan_default'[Year] =
            YEAR(MAX('Loan_default'[Loan_Date_DD_MM_YYYY]))
    )
    -
    CALCULATE(
        SUM('Loan_default'[LoanAmount]),
        'Loan_default'[Year] =
            YEAR(MAX('Loan_default'[Loan_Date_DD_MM_YYYY])) - 1
    ),
    CALCULATE(
        SUM('Loan_default'[LoanAmount]),
        'Loan_default'[Year] =
            YEAR(MAX('Loan_default'[Loan_Date_DD_MM_YYYY])) - 1
    ),
    0
) * 100
```

#### YTD Loan Amount

Calculates year-to-date loan amount while retaining Credit Score Bins and MaritalStatus filters.

```dax
YTD Loan Amount =
CALCULATE(
    SUM('Loan_default'[LoanAmount]),
    DATESYTD('Loan_default'[Loan_Date_DD_MM_YYYY].[Date]),
    ALLEXCEPT(
        'Loan_default',
        'Loan_default'[Credit Score Bins],
        'Loan_default'[MaritalStatus]
    )
)
```

## 2. Calculated columns

These expressions are calculated columns, not measures.

### Age groups

Assigns each borrower to an age category using the specified thresholds.

```dax
Age groups =
IF(
    'Loan_Default'[Age] <= 19, "Teen",
    IF(
        'Loan_Default'[Age] <= 39, "Adults",
        IF(
            'Loan_Default'[Age] <= 59, "Middle Age Adults",
            "Senior Citizens"
        )
    )
)
```

### Credit Score Bins

Categorizes credit scores into four bins.

```dax
Credit Score Bins =
IF(
    'Loan_Default'[CreditScore] <= 400, "Very Low",
    IF(
        'Loan_Default'[CreditScore] <= 450, "Low",
        IF(
            'Loan_Default'[CreditScore] <= 650, "Medium",
            "High"
        )
    )
)
```

### Income Bracket

Assigns an income category using the supplied thresholds.

```dax
Income Bracket =
SWITCH(
    TRUE(),
    'Loan_default'[Income] < 30000, "Low Income",
    'Loan_default'[Income] >= 30000
        && 'Loan_default'[Income] < 60000, "Medium Income",
    'Loan_default'[Income] >= 60000, "High Income"
)
```

### Year

Extracts the calendar year from the loan date.

```dax
Year =
YEAR('Loan_default'[Loan_Date_DD_MM_YYYY].[Date])
```

## 3. Review notes

The formulas above are transcribed from the supplied definitions. Validate these points in Power BI before changing formulas or relying on the measure labels:

1. **Default Rate by Employment Type:** `totalrecords` and `defaultcases` are scalar variables evaluated before the RETURN expression's `CALCULATE`. The later `ALLEXCEPT` does not recalculate those variables. Check whether the employment-type percentages use the intended denominator.
2. **Loans by Education Type:** The expression counts non-blank LoanID rows. Education grouping is supplied by the visual context; the measure itself does not explicitly apply an education filter.
3. **Total loans (Credit Bins):** The expression sums LoanAmount rather than counting loans. Its name may be misleading. It also explicitly filters Age groups to Adults.
4. **Median by Credit Score Bins:** The expression calculates median LoanAmount in the current filter context. Confirm that the visual groups by Credit Score Bins.
5. **Average Loan by Age Group:** Averages the group-level averages returned by AVERAGEX. If group sizes differ, this is not necessarily the same as the overall row-weighted average.
6. **Year-over-year measures:** These use the maximum loan date in the current context and the Year column. Validate behaviour with multiple years selected and when the prior year has no matching records.
7. **YTD Loan Amount:** Confirm the loan-date field is typed as Date and that the model's date configuration supports the intended YTD calculation.
8. **Default data type:** The formulas compare Default to TRUE(). Confirm the model column is Boolean. If it is numeric 0/1, adapt the comparison to the actual data type.
9. **Category boundaries:** Age 19 is Teen, 39 is Adults, and 59 is Middle Age Adults. Credit score 650 is Medium; values above 650 are High.

## 4. Inventory

| Object type | Count |
|---|---:|
| Measures supplied | 13 |
| Calculated columns supplied | 4 |
| Total documented DAX objects | 17 |
