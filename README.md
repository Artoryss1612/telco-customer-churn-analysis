# Telco customer churn

**1,869 of 7,043 customers left (26.54%).** Customers with 0-12 months of service had the highest churn among the groups compared, at **47.44%**. For customers with at least 49 months of service, it was **9.51%**.

![Churn fell from 47.44% in the shortest tenure group to 9.51% in the longest](reports/figures/churn_by_tenure.png)

**First action to test** - Offer a setup and billing review to a random half of flagged first-year customers. Compare 90-day churn and revenue after outreach costs with customers receiving usual service. Among 323 first-year flags in the test sample, 187 customers left. Their monthly bills totaled **$12,843.45**. How much of that revenue a check-in could save remains unknown.

**Prediction tradeoff** - Logistic regression caught 296 of 374 test departures (79.14% recall). Only 296 of 594 flags were correct (49.83% precision), so calling everyone flagged would also reach 298 customers who stayed.

## Where churn was highest

This analysis uses IBM's fictional Telco Customer Churn sample supplied via Kaggle. Each row represents one customer. Churn rate equals the number of customers marked `Churn = Yes` divided by all customers in the group. The file gives no calendar dates for the reporting period. See the [data dictionary](DATASET.md) for definitions and units.

The table shows the highest rate in each comparison. Select a breakdown to see every group.

| Breakdown | Group | Left / total | Churn |
| --- | --- | ---: | ---: |
| [Tenure](reports/figures/churn_by_tenure.png) | 0-12 months | 1,037 / 2,186 | 47.44% |
| [Payment](reports/figures/churn_by_payment.png) | Electronic check | 1,071 / 2,365 | 45.29% |
| [Contract](reports/figures/churn_by_contract.png) | Month-to-month | 1,655 / 3,875 | 42.71% |
| [Internet](reports/figures/churn_by_internet.png) | Fiber optic | 1,297 / 3,096 | 41.89% |
| [Monthly charges](reports/figures/churn_by_charges.png) | $75 to $99.99 | 827 / 2,220 | 37.25% |

The month-to-month group had more departures than the shortest tenure group because it was larger. Groups overlap across breakdowns. The ranking depends on the chosen ranges, and these comparisons cannot establish why customers left.

## How well did the models predict churn?

[Notebook 04](notebooks/04_modeling.ipynb) uses the cleaned CSV and the preprocessing functions in [src/features.py](src/features.py). Five stratified folds produced one validation prediction per training customer. Each fold fitted preprocessing independently. Both trained classifiers used balanced class weights and a 0.50 cutoff.

| Training cross-validation | Recall | Precision | F1 | ROC-AUC | Accuracy |
| --- | ---: | ---: | ---: | ---: | ---: |
| Always predict stay | 0% | Undefined | 0 | 0.5000 | 73.46% |
| Logistic regression | 79.67% | 51.74% | 0.6273 | 0.8460 | 74.88% |
| Random forest | 72.51% | 56.31% | 0.6339 | 0.8444 | 77.78% |

We prioritized recall, with F1 for ties. Logistic regression caught 107 more departures than the forest while raising 270 more false alarms. The baseline flagged nobody, so notebook 04 reports its precision as zero by convention.

**Held-out results** for logistic regression were 79.14% recall, 49.83% precision, 0.6116 F1, 0.8419 ROC-AUC and 73.31% accuracy. It caught 296 departures, missed 78, correctly cleared 737 customers and falsely flagged 298. Outreach to all 594 flagged customers would include about as many customers who stayed as customers who left.

The sample lacks dates for checking feature availability before cancellation. Performance on future customers and the impact of outreach remain unverified.

## What influenced the predictions?

[Notebook 05](notebooks/05_insights.ipynb) fits both classifiers on training customers using the same preprocessing and settings as notebook 04. The table ranks logistic regression fields by their average absolute contribution relative to the training mean, in log-odds units.

| Field | Mean absolute contribution | What it means |
| --- | ---: | --- |
| Tenure including bands | 0.786 | Newer customers generally scored higher. The average tenure contribution dropped across all four bands. |
| Internet service | 0.615 | Fiber optic scored higher than DSL for otherwise identical inputs. |
| Monthly charges | 0.603 | With plan, services, tenure and accumulated charges fixed, a higher monthly bill lowered the fitted score. |
| Contract | 0.577 | Month-to-month customers scored higher than those on two-year contracts. |
| Service count | 0.290 | The count term adds to the score as more options are active. Individual services also have weights, so adding an option can move the combined score either way. |

For example, switching the contract indicators from two-year to month-to-month changes the raw score by about 0.698 minus (-0.834), or 1.532. That corresponds to roughly 4.63 times the model odds. Odds are the score divided by one minus the score. Balanced class weights mean these odds need not reflect actual cancellation odds.

The forest relied most on contract (18.72% of split importance), tenure (17.51%) and total charges (9.18%). These percentages describe the share of improvements in how well the trees separated outcomes. They do not measure a customer's probability of leaving.

**Why the bill result looks surprising.** Notebook 02 compared people with different packages. Here the monthly bill weight measures the contribution left after accounting for the package and other inputs. Monthly charges, services, tenure and accumulated charges overlap. Some combinations may rarely occur. The negative weight gives no evidence that raising prices would improve retention.

## Monthly revenue at risk

[Notebook 04](notebooks/04_modeling.ipynb) sums monthly charges in the 1,409-customer test sample. The logistic model flagged scores of 0.50 or higher.

| Group | Customers | Monthly charges |
| --- | ---: | ---: |
| All flagged accounts | 594 | $45,460.50 |
| Of those, customers who left | 296 | $22,519.85 |
| Of those, customers who stayed | 298 | $22,940.65 |
| Customers who left without a flag | 78 | $4,695.05 |

Use **$45,460.50 per month** as gross exposure for the flagged list. The historical labels narrow this to **$22,519.85 per month** associated with flagged churners. We assume each bill represents one month of recurring revenue at the recorded price. This excludes discounts from future offers, service costs and any partial months. The CSV lacks dates, so we cannot tell whether departures happened in the same month or whether outreach could have prevented them. These amounts apply only to the test sample.

### Three actions to test

| Priority and evidence | Proposed test | How to judge it |
| --- | --- | --- |
| 1. First-year accounts. Of 323 flagged, 187 left, representing $12,843.45 in monthly bills. | Offer a short check-in to review setup, compare the bill with the quoted plan and resolve any issue. | Compare 90-day churn and revenue retained after contact costs. |
| 2. Month-to-month contracts. Observed churn was 42.71% versus 11.27% on one-year contracts. | Offer an optional one-year quote with clear total costs and cancellation terms. Keep the monthly option available. | Compare 90-day churn, net revenue after discounts and complaints. Track renewal after the term ends. |
| 3. Fiber optic accounts. Observed churn was 41.89% versus 18.96% for DSL. | Offer a connection check and route reported problems to technical support. The data does not establish a service fault. | Compare 90-day churn, unresolved tickets and support costs. |

Segment rates use the full sample. Flag counts and bills use the reserved test sample. A customer can qualify for multiple tests. Run them separately or assign each customer to only one experiment.

### Pilot design

First confirm that all inputs are available before cancellation and validate the scores on a later cohort. For the first pilot, randomly assign newly flagged, active first-year customers equally to a check-in offer or usual service. Follow both groups for 90 days from assignment. Include everyone assigned, even those who never answer. Subtract the offer group's churn rate from the usual-service rate to estimate the percentage-point reduction. Review uncertainty and net revenue after outreach costs before expanding. The 90-day window and equal split are proposed design choices.

## Limitations and next steps

- This sample represents a fictional company. The random split cannot show how well the model predicts a future cohort. Check when features become available, define a future churn window and validate on a later group before using the scores.
- The full sample informed exploratory analysis and tenure bands before the split. The held-out results describe this sample and may be optimistic. The preprocessing parameters themselves were fitted within training folds.
- Several inputs describe related services and charges. The model's rankings describe which fields it used. A controlled experiment is needed to establish a retention effect.
- The 0.50 cutoff prioritizes a simple decision rule. Before deployment, compare cutoffs on validation data using actual contact capacity and costs. Review errors across customer groups.

## How to reproduce the analysis

Tested on Windows with Python 3.14.2 and scikit-learn 1.8.0. The requirements pin this version because Windows Code Integrity blocked a compiled extension in 1.10.0 here.

Use Python 3.11 or newer. Place the original `WA_Fn-UseC_-Telco-Customer-Churn.csv` in `data/raw/`. The CSV files are currently untracked. Keep any real customer data private. On Windows, run these commands from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter notebook
```

Run the notebooks in order using Restart Kernel and Run All Cells in each. The last three notebooks import [src/features.py](src/features.py). They recreate the split from the cleaned CSV using seed 42. Notebook 04 also calculates the revenue table.

| Notebook | What to check |
| --- | --- |
| [01 - Clean the data](notebooks/01_data_cleaning.ipynb) | Saves `data/processed/telco_clean.csv` and verifies the export. |
| [02 - Explore churn](notebooks/02_eda_churn_rates.ipynb) | Computes rates and writes five charts to `reports/figures/`. |
| [03 - Prepare features](notebooks/03_features.ipynb) | Checks split membership, encoding and training statistics. |
| [04 - Compare models](notebooks/04_modeling.ipynb) | Selects by validation recall and reports the final test results and monthly bills. |
| [05 - Interpret predictions](notebooks/05_insights.ipynb) | Explains feature contributions, forest importance and pilot design. |

### Data quality and preparation

All 7,043 customers and 21 columns were retained. No duplicate rows or repeated IDs were found. The 11 blank `TotalCharges` values were whitespace, all on accounts with zero months of tenure. We assumed no charges had accumulated and set those totals to zero. The data cannot confirm upfront fees. The other 7,032 amounts were preserved during numeric conversion. The saved file has no missing values.

The training set contains 5,634 customers (1,495 churned), and the test set contains 1,409 (374 churned). Both rates round to 26.54%.

The 50 training columns exclude customer ID and churn. We retained exact tenure alongside its bands and counted phone, internet, multiple lines and six internet add-ons separately. Category indicators and scaling parameters were fitted on training rows only. Each validation fold fitted a fresh preprocessing pipeline. The snapshot does not confirm when each field was recorded relative to cancellation.

See the [project brief](PROJECT_BRIEF.md) and [learning log](PROJECT_LOG.md) for decisions, checks and earlier model runs.
