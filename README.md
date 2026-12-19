# Customer churn analysis

## Status

Phase 0 setup only. Collection and analysis are pending. All results are TBD. The existing project folder is used as the repository root.

## Problem and business questions

Use public activity from Data Science Stack Exchange to measure and predict whether new contributors keep participating. Contributors serve as an analogy for customers. Inactivity does not prove someone stopped reading.

1. What share of new users churn?
2. Who churns most, grouped by first post type, first question answers, answer speed, first post score, early post count, and tags?
3. Can the first 60 days predict churn?
4. Which early experiences are associated with churn?
5. Which three to five actions could improve retention, and how many users a year might they retain under stated assumptions?

## Data source and fixed definition

Collect real data from the [Stack Exchange API v2.3](https://api.stackexchange.com/docs) with `site=datascience`.

Eligible users posted their first question or answer between 2024-01-01 and 2025-06-30 inclusive. Registration date alone does not establish eligibility.

- Observation window covers the first 60 days after the first post.
- Outcome window covers days 61 through 240.
- A user churns if they post no question, answer, or comment in the outcome window.
- Every feature must describe information available within the observation window. Exclude current reputation, `last_access_date`, and activity after day 60.
- Churn rate equals churned users divided by eligible cohort users.

Exact timestamp boundaries, complete outcome windows, cohort discovery, and availability of historical scores must be checked in later phases.

## Planned approach

0. Set up files and review this plan.
1. Confirm endpoints and build collection with caching, quota tracking, and backoff handling. Review a 50-user pilot before scaling toward 3,000–10,000 users as availability and quota allow.
2. Build one row per user, inspect duplicates and missing values, verify eligibility, and save the processed table.
3. Calculate overall and grouped churn rates and produce five to eight charts.
4. Engineer features and split 80/20 with stratification before fitting transformations.
5. Compare a majority-class baseline, logistic regression, and random forest. Cross-validate on training data and evaluate the chosen model once on the test set using recall, precision, F1, ROC-AUC, and a confusion matrix.
6. Explain model drivers with coefficients and feature importance.
7. Propose three to five actions and estimate annual retention impact with explicit assumptions.
8. Complete this README and rerun notebooks from cache.

Use `random_state=42` wherever randomness is involved. Stop after each phase. Optional libraries require approval.

## Setup and files

Python 3.11 or newer is required. The detected interpreter is Python 3.14.2. All listed dependencies are installed in .venv and pip check passed. Versions remain unpinned.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter notebook
```

The existing `.env` is preserved and ignored by Git. Use `STACKEXCHANGE_API_KEY` as the key variable for the future collector. Never print or commit the key. The file was empty at setup verification.

- `src/collect.py` is a Phase 1 placeholder.
- `data/raw/api_cache/` will contain unchanged raw responses and is ignored by Git.
- `data/processed/` will contain the user dataset.
- `notebooks/00_collection_check.ipynb` through `05_insights.ipynb` are unexecuted placeholders.
- `reports/figures/` will contain charts.
- `PROJECT_LOG.md` contains learning notes for each completed step.

## Collection plan

Confirm endpoint behavior before use. Batch up to 100 IDs where supported, honor every response backoff, pause between calls, track quota, and reuse cached requests. Record exact settings and collection date when collection runs.

Unchanged raw responses may contain profile fields, so keep the ignored cache local. Analysis tables and shared outputs will retain numeric user IDs and omit display names, profile links, and profile images.

Collection date, request settings, request count, and collected user count are TBD.

## Results and limitations

Churn rates, charts, model metrics, churn drivers, recommendations, and annual retention estimates are TBD. No data has been collected.

This observational analysis can identify associations. Causal effects require further validation. API coverage, deleted activity, cohort completeness, and historical feature availability need review.

## Attribution

Source content belongs to Data Science Stack Exchange contributors and Stack Exchange and is licensed CC BY-SA. Retain applicable license details and attribution when reusing content.

## Phase 0 checkpoint

Review the README plan and confirm the API key is in `.env`. Then say “continue” to authorize Phase 1.
