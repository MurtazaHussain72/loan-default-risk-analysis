# Loan Default & Financial Risk Analysis

[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![SQL Server](https://img.shields.io/badge/Database-SQL%20Server-CC2927?logo=microsoftsqlserver&logoColor=white)](https://www.microsoft.com/en-us/sql-server)
[![DAX](https://img.shields.io/badge/Analytics-DAX-512BD4)](https://learn.microsoft.com/en-us/dax/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Repository checks](https://github.com/MurtazaHussain72/loan-default-risk-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/MurtazaHussain72/loan-default-risk-analysis/actions/workflows/ci.yml)

A business intelligence project that analyzes loan portfolio data to surface default patterns, borrower risk characteristics, and portfolio trends through an interactive Power BI dashboard.

> **Project type:** Financial Analytics · Credit Risk Analysis · Business Intelligence

## Dashboard Preview

<!-- Replace this preview with a hosted interactive demo link if one becomes available. -->
![Loan Default and Financial Risk Dashboard](Screenshots/loan-default-overview.png)

| Dashboard page | Preview |
|---|---|
| Loan Default & Overview | ![Loan Default Overview](Screenshots/loan-default-overview.png) |
| Applicant Demographics & Financial Profile | ![Applicant Demographics](Screenshots/applicant-demographics.png) |
| Financial Risk Metrics | ![Financial Risk Metrics](Screenshots/financial-risk-metrics.png) |

**Interactive report:** Download [loan_default.pbix](loan_default.pbix) and open it in Power BI Desktop. A publicly hosted live report is not currently provided.

## Business Problem

Lenders need to understand where default risk is concentrated across a loan portfolio. Looking at total lending or borrower income in isolation can hide patterns across employment type, credit score, loan purpose, demographics, and time.

This project explores borrower and loan attributes to help answer questions such as:

- How does default rate vary across employment types and borrower segments?
- How are loan amounts distributed by purpose, credit score, and demographics?
- How do loan activity and defaults change over time?
- Which borrower and financial attributes are associated with higher portfolio exposure?

## Analytical Solution

The project uses Microsoft SQL Server and Power BI Dataflows as the data foundation, with Power BI and DAX providing the reporting and analytical layer. The dashboard organizes portfolio analysis into three views: overall loan performance, borrower profiles, and financial risk metrics.

## Dataset Overview

| Attribute | Description |
|---|---|
| Records | 255,347 |
| Columns | 19 |
| Coverage | Approximately 6 years |
| Missing values | None, as reported in the project dataset |
| Source | Public dataset |
| Key fields | Income, credit score, loan amount, DTI ratio, interest rate, employment type, loan purpose, and default status |

The source dataset is not included in this repository. Refer to the original public dataset provider for its terms of use and access instructions.

## Dashboard Features

### 1. Loan Default & Overview
- Loan amount by purpose: home, business, education, auto, and other.
- Average income by employment type.
- Default rate by employment type.
- Average loan amount by age group.
- Year-wise default trend.

### 2. Applicant Demographics & Financial Profile
- Loan amount by credit score segment.
- Loan distribution by credit score.
- Mortgage and dependent analysis.
- Loan distribution by education level.
- Average loan amount by age and marital status.

### 3. Financial Risk Metrics
- Year-over-year loan growth.
- Year-over-year default growth.
- Year-to-date loan amount by credit score and marital status.
- Decomposition tree analysis across income and employment type.

## Selected Business Insights

The following findings are reported by the current dashboard:

- Default rate is approximately **11–12%** across the analyzed portfolio.
- Employment type is an important dimension when comparing default rates.
- Income alone does not provide a complete view of borrower risk.
- Loan exposure is concentrated in medium and high credit-score segments.

These are descriptive portfolio observations, not proof of causation or a substitute for a validated credit-scoring model.

**Extended analysis:** Additional exploratory findings calculated from the source CSV are documented in [docs/INSIGHTS.md](docs/INSIGHTS.md). Reproducible MySQL queries are available in [analysis/additional_analysis.sql](analysis/additional_analysis.sql). A separate exploratory logistic regression experiment, its time-based evaluation, and limitations are documented in [docs/MODELING_ANALYSIS.md](docs/MODELING_ANALYSIS.md), with reproducible Python code in [analysis/logistic_regression_analysis.py](analysis/logistic_regression_analysis.py). These supplementary analyses are kept separate from the original dashboard findings.

## Technology Stack

| Technology | Role |
|---|---|
| Microsoft SQL Server | Data storage and database layer |
| Power BI Dataflows | Data integration into the reporting environment |
| Power BI Desktop | Dashboard development and visualization |
| DAX | Measures, calculations, and time-based analysis |
| Data modeling | Organizing data for analytical reporting |

## Repository Structure

```text
loan-default-risk-analysis/
├── Screenshots/
│   ├── loan-default-overview.png
│   ├── applicant-demographics.png
│   └── financial-risk-metrics.png
├── analysis/
│   ├── additional_analysis.sql
│   ├── logistic_regression_analysis.py
│   └── requirements_modeling.txt
├── docs/
│   ├── DATA_DICTIONARY.md
│   ├── DAX_MEASURES.md
│   ├── INSIGHTS.md
│   └── MODELING_ANALYSIS.md
├── loan_default.pbix
├── README.md
├── LICENSE
└── .github/
    └── workflows/
        └── ci.yml
```

## Getting Started

### Prerequisites

- Windows with [Power BI Desktop](https://www.microsoft.com/en-us/download/details.aspx?id=58494).
- Access to the SQL Server environment used by the project, if you intend to reproduce the data pipeline.
- Access to the configured Power BI Dataflow and its source permissions to refresh connected data.

### Open the dashboard

1. Clone this repository:

   ```bash
   git clone https://github.com/MurtazaHussain72/loan-default-risk-analysis.git
   cd loan-default-risk-analysis
   ```

2. Open `loan_default.pbix` in Power BI Desktop.
3. If prompted, authenticate to the configured data source and Dataflow.
4. Review the report pages and interact with the available visuals, filters, and drill-down features.
5. To refresh the report, confirm that the required Dataflow and SQL Server connections are available and that your account has permission to access them.

> **Note:** The PBIX file may contain environment-specific connection settings. You may need to update data-source credentials or connection references before refreshing. The source dataset and Dataflow configuration are not bundled with this repository.

## Usage Example

Use the dashboard to investigate a portfolio question:

1. Open **Loan Default & Overview** and compare default rates across employment types.
2. Move to **Applicant Demographics & Financial Profile** to inspect the credit-score and borrower segments behind portfolio exposure.
3. Review **Financial Risk Metrics** to examine year-over-year changes and explore contributing dimensions with the decomposition tree.

For a presentation or portfolio review, use the report pages together to connect portfolio-level trends with borrower-level characteristics.

## Limitations

- This is an exploratory business intelligence project, not a production underwriting or automated loan approval system.
- Descriptive associations should not be interpreted as causal relationships.
- Results depend on the coverage, definitions, and quality of the underlying public dataset.
- No predictive model performance is claimed in this repository.

## License

This project is licensed under the [MIT License](LICENSE).

---

**Author:** [Murtaza Hussain](https://github.com/MurtazaHussain72)
