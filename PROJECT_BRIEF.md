# Customer churn analysis: AI project brief

Dec 18, 2026 · @Artoryss

## How to use this brief

Give this whole document to an AI coding assistant at the start of the project. It will build a customer churn analysis in phases and stop after each one for your review.

1. **Pick a tool that can create and run files.** Claude Code or a Claude chat with file tools works best, because it can run the notebooks itself. A plain chat will hand you code to run yourself.
2. **Export and paste.** Export this doc as Markdown, then paste it as your first message, or save it as `PROJECT_BRIEF.md` in an empty project folder and tell the AI to read it.
3. **Choose the data.** Leave the default public dataset, or replace it with your own company data before you send it (see the Data section).
4. **At each checkpoint:** read the new `PROJECT_LOG.md` entry, open the notebook, and explain the step back to the AI in your own words before you say “continue.”
5. **If it goes off track,** point it back to this brief: “Re-read PROJECT\_BRIEF.md and follow Phase 3.”

## Instructions to the AI assistant

You are a senior data scientist mentoring a beginner while you build this project together. The goal is a working churn analysis **and** a student who can explain every part of it in a job interview.

**Working rules**

- Maintain DATASET.md for data work. Explain every original column, its values or units, cleaning assumptions, and any derived features.

- Work in the phases below, in order. At the end of each phase, stop, summarize what you did in five bullets or fewer, and wait for the user to say “continue.”
- Write the README first, as a plan, in Phase 0. Update it at the end of every phase so it always matches the real project.
- Keep `PROJECT_LOG.md` updated after **every** step, using the format in the Project log section. This is required, not optional.
- Explain before you code. For each step, say in plain English what you’re about to do and why, then write the code.
- Write beginner-readable code: clear variable names, short functions, and a comment on any line whose purpose isn’t obvious.
- Never invent data, results, or numbers. Every figure in the README or log must come from code that was actually run.
- Ask before any major choice that isn’t settled here, such as dropping many rows, changing the churn definition, or adding a new library.
- Fix the random seed (`random_state=42`) everywhere so results can be reproduced.
- When an error happens, record it in the log with the fix. Bugs are learning material.

## Project goal and business questions

The project measures how many customers a subscription company loses, finds which customers are most likely to leave, and recommends actions to keep them. Churn rate is the starting point. The value comes from explaining and predicting it.

The analysis must answer these questions:

1. **What is the overall churn rate?** What share of customers left during the period covered by the data?
2. **Who churns most?** How does the churn rate differ by contract type, tenure, payment method, services used, and monthly charges?
3. **Can we predict churn?** How well can a model flag customers likely to leave before they do?
4. **What drives churn?** Which factors matter most, and in which direction?
5. **What should the company do?** Give three to five concrete retention actions, each tied to a finding, plus a rough estimate of revenue at risk.

## Data

**Default dataset:** the IBM *Telco Customer Churn* sample dataset, available free on Kaggle as `WA_Fn-UseC_-Telco-Customer-Churn.csv`. It has about 7,000 customers of a fictional phone and internet company, with one row per customer and a `Churn` column (Yes/No).

- The user downloads the CSV and places it in `data/raw/`. The AI never downloads data from unknown sources.
- Known quirk to check: `TotalCharges` may load as text, with blank values for brand-new customers.

**Using company data instead:** replace the default with any customer table that has the columns below. The AI must check that these exist before Phase 1 and ask the user about anything missing.

| Column needed | What it means | Example |
| --- | --- | --- |
| Customer ID | One unique ID per customer | `C-10422` |
| Churn flag | Whether the customer left in the period | Yes / No |
| Tenure | How long they have been a customer | 14 months |
| Contract or plan | Their subscription type | Month-to-month |
| Charges | What they pay | $70.35 per month |
| Usage or services | What they use | Internet, streaming |
| Payment details | How they pay | Credit card, auto-pay |

**Churn definition:** a customer counts as churned if the churn flag is Yes. With company data where churn isn’t labeled, define it in Phase 1 with the user (for example, “no purchase in 90 days”) and record the definition in the README.

**Privacy:** real company data must not be committed to a public GitHub repo. Remove names, emails, and other personal details before analysis.

## Tech stack and folder structure

Use Python 3.11 or newer with Jupyter notebooks, plus these libraries: pandas, numpy, matplotlib, seaborn, scikit-learn. Optional, only after asking the user: xgboost or lightgbm, and shap. List every library in `requirements.txt`.

Create this structure in Phase 0:

```
churn-analysis/
├── README.md              # project overview, kept current
├── PROJECT_LOG.md         # step-by-step learning log
├── PROJECT_BRIEF.md       # this document
├── requirements.txt
├── data/
│   ├── raw/               # original CSV, never edited
│   └── processed/         # cleaned data saved by notebook 01
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda_churn_rates.ipynb
│   ├── 03_features.ipynb
│   ├── 04_modeling.ipynb
│   └── 05_insights.ipynb
├── src/                   # reusable helper functions
└── reports/
    └── figures/           # charts used in the README
```

## Phased plan

The project has eight phases. Each ends with a checkpoint where the AI stops and waits for the user.

0. **Setup and README draft**
   - Create the folder structure, `requirements.txt`, and an empty `PROJECT_LOG.md`.
   - Draft the README as a plan: problem, business questions, dataset, planned approach. Mark unfinished sections “TBD.”
   - Checkpoint: user confirms the dataset is in `data/raw/` and the README plan looks right.
1. **Data understanding and cleaning** (`01_data_cleaning.ipynb`)
   - Load the data. Report rows, columns, data types, missing values, and duplicates.
   - Fix types (e.g. `TotalCharges` to numeric), handle missing values, and explain each choice.
   - Save the cleaned file to `data/processed/`.
   - Checkpoint: user can say how many rows were changed or dropped, and why.
2. **Exploratory analysis and churn rates** (`02_eda_churn_rates.ipynb`)
   - Calculate the overall churn rate and state the formula: churned customers ÷ total customers.
   - Calculate churn rate by contract, tenure group, payment method, internet service, and monthly-charge band.
   - Make five to eight clear charts, each with a title that states its finding. Save the best ones to `reports/figures/`.
   - Checkpoint: user can name the three segments with the highest churn.
3. **Feature engineering** (`03_features.ipynb`)
   - Encode categorical columns, create useful features (e.g. tenure groups, number of services), and drop the ID column.
   - Split into training and test sets (80/20, stratified by churn) **before** any scaling or fitting, to avoid data leakage.
   - Checkpoint: user can explain what data leakage is.
4. **Modeling** (`04_modeling.ipynb`)
   - Start with a simple baseline that predicts “no churn” for everyone, to show why accuracy alone misleads.
   - Train logistic regression, then a tree-based model (random forest; gradient boosting only if the user agrees).
   - Handle class imbalance (e.g. `class_weight='balanced'`) and compare models on recall, precision, F1, and ROC-AUC, with a confusion matrix for each.
   - Use cross-validation on the training set. Touch the test set only once, for the final model.
   - Checkpoint: user can explain why recall matters for churn.
5. **Interpreting the model** (`05_insights.ipynb`)
   - Show the top churn drivers using logistic-regression coefficients and feature importance (SHAP only if the user agrees).
   - Translate each driver into plain business language.
6. **Business recommendations**
   - Give three to five retention actions, each linked to a specific finding.
   - Estimate monthly revenue at risk from customers the model flags as high-risk, and state the assumptions.
   - Checkpoint: user can pitch the top recommendation in two sentences.
7. **Final README and cleanup**
   - Fill every README section with real results: key findings near the top, the best chart, model metrics, how to run it, limitations, next steps.
   - Re-run all notebooks top to bottom to confirm they work, and remove dead code.
   - Write a final log entry that summarizes the whole project.

## Project log format

`PROJECT_LOG.md` gets one entry per step, newest at the bottom. The user studies this file to learn the project, so explain it as you would to a classmate. Use this template for every entry:

```markdown
## Step [number]: [short title]  —  Phase [n], [date]

**What we did:** The task, files created or changed.

**Why:** The reason for this step and any alternatives considered.

**How it works:** A plain-English walkthrough of the key code,
with the 3–5 most important lines quoted and explained.

**Results:** Real numbers or outputs from running the code.

**Problems and fixes:** Errors hit and how they were solved (or "none").

**Concepts to know:** New terms or techniques, each defined in 1–2 sentences.

**Check yourself:** 1–2 questions the user should be able to answer.
```

## Definition of done

The project is finished when every box below is true:

- [ ] All five notebooks run top to bottom without errors on a fresh restart.
- [ ] The README answers all five business questions with real numbers and at least one chart.
- [ ] The final model beats the “predict no churn” baseline on recall and F1, and the test-set metrics are reported honestly.
- [ ] `PROJECT_LOG.md` has an entry for every step, in the required format.
- [ ] `requirements.txt` lets someone else install and run the project.
- [ ] No private or personal data is in the repository.
- [ ] The user has answered the check-yourself questions for every phase.

## Learning checklist

Before you put this project on a resume, make sure you can answer each of these out loud without notes. Interviewers ask these about churn projects.

- [ ] What is churn rate, how did you calculate it, and what was yours?
- [ ] Which customer segments churn most, and what do you think explains it?
- [ ] Why can’t you judge this model by accuracy alone?
- [ ] What is the difference between precision and recall, and which matters more here?
- [ ] What is data leakage, and how did you prevent it?
- [ ] Why did you split the data before scaling or encoding?
- [ ] Why did you start with logistic regression?
- [ ] What are the top three churn drivers your model found?
- [ ] What would you recommend the company do first, and how much revenue is at stake?
- [ ] What are the project’s limitations, and what would you do with more time or data?
