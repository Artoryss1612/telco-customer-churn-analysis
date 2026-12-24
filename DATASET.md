# Telco dataset dictionary

One row represents one customer in the IBM fictional Telco sample supplied in `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`. The cleaned version is `data/processed/telco_clean.csv`. Both have 7,043 rows and the same 21 columns.

The file contains no reporting dates or currency metadata. This project displays charges with a dollar sign, following the sample's presentation. Exact measurement dates and the timing of attributes relative to cancellation are unavailable.

## Original columns

| Column | Meaning | Values or units | Project treatment |
| --- | --- | --- | --- |
| `customerID` | Identifier for a customer | Unique text | Check duplicates, then exclude from predictors |
| `gender` | Recorded gender category | Female, Male | Categorical predictor |
| `SeniorCitizen` | Whether the customer is classified as a senior citizen | 1 means yes, 0 means no | Binary predictor. Age threshold is not specified in the CSV |
| `Partner` | Whether the customer has a partner | Yes, No | Categorical predictor |
| `Dependents` | Whether the customer has dependents | Yes, No | Categorical predictor |
| `tenure` | How long the customer has been with the company | Whole months | Numeric predictor |
| `PhoneService` | Whether the customer has phone service | Yes, No | Categorical predictor |
| `MultipleLines` | Whether the customer has multiple phone lines | Yes, No, No phone service | Unavailable service is kept as a separate category |
| `InternetService` | Internet service type | DSL, Fiber optic, No | No means no internet service |
| `OnlineSecurity` | Whether the customer has the online security add-on | Yes, No, No internet service | Categorical predictor |
| `OnlineBackup` | Whether the customer has the online backup add-on | Yes, No, No internet service | Categorical predictor |
| `DeviceProtection` | Whether the customer has the device protection add-on | Yes, No, No internet service | Categorical predictor |
| `TechSupport` | Whether the customer has the technical support add-on | Yes, No, No internet service | Categorical predictor |
| `StreamingTV` | Whether the customer has the streaming TV service | Yes, No, No internet service | Categorical predictor |
| `StreamingMovies` | Whether the customer has the streaming movies service | Yes, No, No internet service | Categorical predictor |
| `Contract` | Current agreement type | Month-to-month, One year, Two year | Categorical predictor. Agreement length differs from elapsed tenure |
| `PaperlessBilling` | Whether the customer uses paperless billing | Yes, No | Categorical predictor |
| `PaymentMethod` | Recorded payment method | Electronic check, Mailed check, Bank transfer (automatic), Credit card (automatic) | Categorical predictor |
| `MonthlyCharges` | Monthly amount charged to the customer | Numeric currency amount per month | Numeric predictor |
| `TotalCharges` | Cumulative amount charged to the customer | Text in raw CSV, numeric amount in cleaned CSV | Converted to float64. Filled 11 whitespace-only values with zero, all at zero tenure |
| `Churn` | Whether the customer left during the sample's reporting period | Yes, No | Target label. Excluded from predictors |

Tenure and contract can differ. Someone can have 36 months of tenure while using a month-to-month agreement.

The zero replacements for TotalCharges are estimates of accumulated charges for new accounts. No blank totals had positive tenure. Upfront fees cannot be confirmed from the file.

## Added fields

These fields are computed in the notebooks or `src/features.py`. They are not added to the cleaned CSV.

| Field | Meaning and construction | Used in |
| --- | --- | --- |
| `left`, `churned`, or `target` | Churn expressed as True or 1 for Yes and False or 0 for No | Notebook summaries and model outcome |
| `Months` | Tenure grouped into 0–12, 13–24, 25–48 and 49+ months | Notebook 02 |
| `Bill` | Monthly charges grouped into under $50, $50–74.99, $75–99.99 and $100+ | Notebook 02. A boundary amount belongs to the group starting at that boundary |
| `tenure_group` | Same tenure bands, labeled 0-12, 13-24, 25-48 and 49+ | Model preprocessing |
| `service_count` | One each for phone and internet, plus each enabled multiple-lines, security, backup, protection, support, TV and movies option | Model preprocessing. Possible range 0–9. Counts options, not physical connections |

Categorical predictors become separate indicator columns, such as `category__Contract_Month-to-month`. A value of 1 means the category applies. Unknown categories receive zero across that field's indicators.

Tenure, monthly charges, total charges and service count are standardized using training means and standard deviations. Their transformed values express distance from the training mean in standard deviations. `SeniorCitizen` remains 0 or 1. Preprocessing is refitted inside each training fold.

## Prediction and revenue calculations

| Field in notebook 04 | Meaning |
| --- | --- |
| `test_scores` | Churn scores from the selected model, between 0 and 1. Class weighting limits their interpretation as probabilities. |
| `flagged` | True when the score is at least 0.50. |
| `left` | True when the observed test label is Yes. |
| `cents` | MonthlyCharges multiplied by 100 and rounded to a whole number for summation. |

## Reading the results

A departure means a customer whose Churn label is Yes. Group churn rate is departures in the group divided by all customers in that group. Groups from different breakdowns can overlap.

These records describe a fictional sample. Associations and predictive results do not establish the effect of a retention action. The lack of dates limits claims about predicting future cancellations.
