# DAX Measures Reference

## Scope and extraction note

This inventory was extracted from the report visual queries in `loan_default.pbix`. It records measures referenced by the report pages. The PBIX semantic model stores measure definitions in its compressed data model; the DAX expressions were not available from the report layout metadata inspected for this document.

**Important:** DAX formulas are intentionally not guessed. Replace each `[DAX expression pending]` entry with the exact expression exported from the semantic model before treating this as a complete formula reference.

## Measures referenced by report visuals

### Loan Default & Overview

| Measure | Report context | DAX expression |
|---|---|---|
| `Loan Amount by Purpose` | Loan amount grouped by loan purpose | [DAX expression pending] |
| `Average Income by Employment Type` | Average borrower income grouped by employment type | [DAX expression pending] |
| `Default Rate by Employment Type` | Default rate grouped by employment type | [DAX expression pending] |
| `Average Loan by Age Group` | Average loan amount grouped by age group | [DAX expression pending] |
| `Default Rate by Year` | Default rate trend by year | [DAX expression pending] |

### Applicant Demographics & Financial Profile

| Measure | Report context | DAX expression |
|---|---|---|
| `Median by Credit Score Bins` | Median metric across credit-score bins | [DAX expression pending] |
| `Average Loan Amt(High Credit)` | Average loan amount for the high-credit segment | [DAX expression pending] |
| `Total loans (Credit Bins)` | Loan count grouped by credit-score bins | [DAX expression pending] |
| `Total Loan (Middle Age Adults)` | Total loan metric for the middle-age adult segment | [DAX expression pending] |
| `Loans by Education Type` | Loan count grouped by education type | [DAX expression pending] |

### Financial Risk Metrics

| Measure | Report context | DAX expression |
|---|---|---|
| `YOY Loan Amount Change` | Year-over-year change in loan amount | [DAX expression pending] |
| `YOY Default Loans Change` | Year-over-year change in default loans | [DAX expression pending] |
| `YTD Loan Amount` | Year-to-date loan amount | [DAX expression pending] |

## How to complete the formulas

1. Open `loan_default.pbix` in Power BI Desktop.
2. Connect DAX Studio to the open Power BI model.
3. Use DAX Studio's model metadata / DMV query capability to export the measure names, home tables, and expressions (for example, the model's measures metadata).
4. Match the exported expressions to the measure names in this document.
5. Verify the formatting, filter context, and date-table assumptions before documenting business interpretations.

## Notes

- The report layout references 13 distinct measures across its three pages.
- This inventory describes measures used by report visuals; it does not claim to include hidden, unused, or supporting measures that are not referenced by those visuals.
- Time-intelligence measures such as year-over-year and year-to-date calculations depend on the model's date configuration and filter context. Their exact implementation must be taken from the semantic model.
