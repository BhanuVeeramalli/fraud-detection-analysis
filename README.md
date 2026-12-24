# Fraud Detection and Transaction Risk Analysis

Cleans transaction data, engineers features, trains a Logistic Regression model to flag
possible fraud, and exports scored results for a Power BI dashboard.

**Data:** synthetic practice data created by `generate_data.py`, not real transactions.

## Run
    pip install -r requirements.txt
    python generate_data.py
    python fraud_detection.py

SQL analysis is in `queries.sql`.

## Results (test set, 5,000 transactions)
| Metric | Value |
|---|---|
| Fraud recall | 65.9% |
| Fraud precision | 4.5% |
| Accuracy | 75.7% |

Fraud is only 1.7% of the data, so accuracy alone is misleading. The model catches about
two thirds of fraud but raises many false alarms.

## Next steps
- Tune the decision threshold and try tree-based models
- Build a Power BI dashboard from `scored_transactions.csv`
