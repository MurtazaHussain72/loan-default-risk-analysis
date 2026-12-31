# Data Dictionary

## Dataset profile

| Property | Observed value |
|---|---:|
| File analyzed | `Loan_default.csv` |
| Records | 255,347 |
| Columns | 19 |
| Unique loan IDs | 255,347 |
| Duplicate loan IDs | 0 |
| Missing values | 0 across all columns |
| Loan date coverage | 2013-01-01 to 2018-12-31 |

This dictionary was prepared by inspecting the supplied CSV file. The dataset itself is not committed to this repository.

## Field definitions

| Column | Observed type | Description |
|---|---|---|
| `LoanID` | Text | Unique identifier for a loan record. All 255,347 values in the inspected file are unique. |
| `Age` | Integer | Borrower's age. |
| `Income` | Integer | Borrower's reported income. The currency and income period are not specified in the file. |
| `LoanAmount` | Integer | Amount of the loan. The currency is not specified in the file. |
| `CreditScore` | Integer | Borrower's credit score. |
| `MonthsEmployed` | Integer | Number of months the borrower has been employed. |
| `NumCreditLines` | Integer | Number of credit lines associated with the borrower. |
| `InterestRate` | Decimal | Interest rate associated with the loan. Confirm whether this is an annual percentage rate in the source documentation. |
| `LoanTerm` | Integer | Loan term. Values range from 12 to 60; confirm the unit in the original dataset documentation before interpreting it. |
| `DTIRatio` | Decimal | Debt-to-income ratio. Values range from 0.10 to 0.90. |
| `Education` | Text | Borrower's education category. |
| `EmploymentType` | Text | Borrower's employment category. |
| `MaritalStatus` | Text | Borrower's marital status category. |
| `HasMortgage` | Text | Indicates whether the borrower has a mortgage (`Yes`/`No`). |
| `HasDependents` | Text | Indicates whether the borrower has dependents (`Yes`/`No`). |
| `LoanPurpose` | Text | Stated purpose category for the loan. |
| `HasCoSigner` | Text | Indicates whether the loan has a co-signer (`Yes`/`No`). |
| `Default` | Integer | Target/outcome field: `1` indicates default and `0` indicates no default in this dataset. |
| `Loan Date (DD/MM/YYYY)` | Text | Loan date. **The column name's stated format conflicts with the observed values:** values such as `10/15/2018` require month/day/year parsing. Parsing the full column as `MM/DD/YYYY` succeeds for all records and gives a date range of 2013-01-01 to 2018-12-31. |

## Observed categorical values

| Column | Values observed |
|---|---|
| `Education` | High School, Bachelor's, Master's, PhD |
| `EmploymentType` | Full-time, Part-time, Self-employed, Unemployed |
| `MaritalStatus` | Married, Divorced, Single |
| `HasMortgage` | Yes, No |
| `HasDependents` | Yes, No |
| `LoanPurpose` | Home, Business, Education, Auto, Other |
| `HasCoSigner` | Yes, No |
| `Default` | 0, 1 |

## Data-quality checks performed

- Confirmed the CSV contains 255,347 records and 19 columns.
- Confirmed there are no null values in the inspected columns.
- Confirmed `LoanID` is unique across all records.
- Confirmed `Default` contains only 0 and 1.
- Parsed all loan-date values using `MM/DD/YYYY`; parsing with `DD/MM/YYYY` does not work for all records.

## Interpretation notes

- Currency, income period, interest-rate convention, and loan-term unit are not explicitly documented in the CSV. Do not infer or publish those units without checking the original dataset source.
- The `Default` field is an observed outcome label. This project describes portfolio patterns and does not establish causal relationships.
- The dataset contains borrower-level attributes. Treat the data responsibly and avoid using demographic attributes as standalone grounds for lending decisions.
