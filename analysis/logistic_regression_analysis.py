"""Exploratory logistic regression for the loan-default dataset.

Run:
  python analysis/logistic_regression_analysis.py --input Loan_default.csv

This is an educational analysis, not an underwriting or credit-scoring system.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, mannwhitneyu
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score, balanced_accuracy_score, brier_score_loss,
    confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATE_COL = "Loan Date (DD/MM/YYYY)"
NUMERIC = [
    "Age", "Income", "LoanAmount", "CreditScore", "MonthsEmployed",
    "NumCreditLines", "InterestRate", "LoanTerm", "DTIRatio",
]
CATEGORICAL = [
    "Education", "EmploymentType", "MaritalStatus", "HasMortgage",
    "HasDependents", "LoanPurpose", "HasCoSigner",
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="Loan_default.csv")
    parser.add_argument("--output-dir", default="analysis/output")
    args = parser.parse_args()

    raw = pd.read_csv(args.input)
    raw["LoanDate"] = pd.to_datetime(raw[DATE_COL], format="%m/%d/%Y", errors="coerce")
    if raw["LoanDate"].isna().any():
        raise ValueError("Date parsing failed. Expected MM/DD/YYYY values.")
    if not set(raw["Default"].dropna().unique()).issubset({0, 1}):
        raise ValueError("Default must contain only 0 and 1.")

    data = raw.drop(columns=[DATE_COL, "LoanID"]).dropna(subset=["Default"]).copy()
    train = data[data["LoanDate"].dt.year <= 2017]
    test = data[data["LoanDate"].dt.year == 2018]
    X_train, y_train = train[NUMERIC + CATEGORICAL], train["Default"].astype(int)
    X_test, y_test = test[NUMERIC + CATEGORICAL], test["Default"].astype(int)

    preprocessor = ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]), NUMERIC),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore", drop="first")),
        ]), CATEGORICAL),
    ])
    model = Pipeline([
        ("preprocess", preprocessor),
        ("logistic", LogisticRegression(max_iter=2000, solver="lbfgs")),
    ])
    model.fit(X_train, y_train)
    probability = model.predict_proba(X_test)[:, 1]
    predicted = (probability >= 0.50).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, predicted, labels=[0, 1]).ravel()

    metrics = {
        "train_rows": int(len(train)),
        "test_rows": int(len(test)),
        "train_default_rate_pct": round(float(y_train.mean() * 100), 2),
        "test_default_rate_pct": round(float(y_test.mean() * 100), 2),
        "roc_auc": round(float(roc_auc_score(y_test, probability)), 4),
        "average_precision": round(float(average_precision_score(y_test, probability)), 4),
        "brier_score": round(float(brier_score_loss(y_test, probability)), 4),
        "threshold_0_50": {
            "precision": round(float(precision_score(y_test, predicted, zero_division=0)), 4),
            "recall": round(float(recall_score(y_test, predicted, zero_division=0)), 4),
            "f1": round(float(f1_score(y_test, predicted, zero_division=0)), 4),
            "balanced_accuracy": round(float(balanced_accuracy_score(y_test, predicted)), 4),
            "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp),
        },
    }

    thresholds = []
    for threshold in [0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50]:
        pred = (probability >= threshold).astype(int)
        a, b, c, d = confusion_matrix(y_test, pred, labels=[0, 1]).ravel()
        thresholds.append({
            "threshold": threshold,
            "precision": precision_score(y_test, pred, zero_division=0),
            "recall": recall_score(y_test, pred, zero_division=0),
            "f1": f1_score(y_test, pred, zero_division=0),
            "flagged_pct": pred.mean() * 100,
            "true_negative": int(a), "false_positive": int(b),
            "false_negative": int(c), "true_positive": int(d),
        })

    names = model.named_steps["preprocess"].get_feature_names_out()
    coef = model.named_steps["logistic"].coef_[0]
    coefficients = pd.DataFrame({"feature": names, "coefficient": coef})
    coefficients["odds_ratio"] = np.exp(coefficients["coefficient"])
    coefficients = coefficients.sort_values("coefficient", ascending=False)

    numeric_tests = []
    for column in NUMERIC:
        default = data.loc[data.Default == 1, column].to_numpy()
        nondefault = data.loc[data.Default == 0, column].to_numpy()
        statistic, p_value = mannwhitneyu(default, nondefault, alternative="two-sided")
        rbc = 2 * statistic / (len(default) * len(nondefault)) - 1
        numeric_tests.append({
            "feature": column, "p_value": float(p_value),
            "rank_biserial_correlation": float(rbc),
            "median_default": float(np.median(default)),
            "median_nondefault": float(np.median(nondefault)),
        })

    categorical_tests = []
    for column in CATEGORICAL:
        table = pd.crosstab(data[column], data.Default)
        chi2, p_value, _, _ = chi2_contingency(table)
        n = table.to_numpy().sum()
        v = np.sqrt(chi2 / (n * min(table.shape[0] - 1, table.shape[1] - 1)))
        categorical_tests.append({
            "feature": column, "p_value": float(p_value), "cramers_v": float(v),
        })

    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "model_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    pd.DataFrame(thresholds).to_csv(output / "threshold_comparison.csv", index=False)
    coefficients.to_csv(output / "logistic_coefficients.csv", index=False)
    pd.DataFrame(numeric_tests).to_csv(output / "numeric_significance_tests.csv", index=False)
    pd.DataFrame(categorical_tests).to_csv(output / "categorical_significance_tests.csv", index=False)
    print(json.dumps(metrics, indent=2))
    print(f"Analysis outputs saved to {output}")


if __name__ == "__main__":
    main()
