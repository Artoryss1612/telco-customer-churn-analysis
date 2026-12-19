# Telco customer churn

How can a subscription company identify customers likely to leave and decide where to focus retention efforts? This project uses IBM's fictional Telco Customer Churn sample supplied via Kaggle. Each row represents one customer. A customer churned when `Churn` is `Yes`. The CSV gives no calendar dates for the reporting period.

## Questions and results

| Business question | Result |
| --- | --- |
| What share of customers left? | TBD |
| How does churn vary by contract, tenure, payment method, services and monthly charges? | TBD |
| How accurately can we flag customers likely to leave? | TBD |
| Which factors are associated with churn, and in which direction? | TBD |
| Which retention actions should we try, and how much monthly revenue is at risk? | TBD |

## Run locally

Use Python 3.11 or newer. Place the original `WA_Fn-UseC_-Telco-Customer-Churn.csv` in `data/raw/`. Raw and processed CSV files stay local. On Windows, run these commands from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter notebook
```

## Cleaning

TBD. Run `notebooks/01_data_cleaning.ipynb` first.

## Analysis plan

1. Check customer IDs, data types, duplicates, blanks and churn labels. Save the cleaned CSV in `data/processed/`.
2. Use notebook 02 to calculate overall and segment churn rates and save charts in `reports/figures/`.
3. In notebook 03, remove the identifier from predictors, split 80/20 by churn class and fit transformations on training data only. Use `random_state=42` for random operations.
4. In notebook 04, compare a no-churn baseline, logistic regression and random forest. Cross-validate on training data and evaluate the final model once on the test set using recall, precision, F1, ROC-AUC and a confusion matrix.
5. In notebook 05, interpret coefficients and feature importance. Check whether predictors would have been available before customers left.
6. Recommend three to five retention actions and estimate monthly revenue at risk with explicit assumptions.
7. Rerun all notebooks, document limitations and publish the findings here.

Notebooks 02 through 05 are placeholders. Reusable functions belong in `src/`. See [the brief](PROJECT_BRIEF.md) and [the learning log](PROJECT_LOG.md) for checkpoints and decisions.
