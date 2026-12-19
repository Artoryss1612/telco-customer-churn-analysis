# Customer churn analysis: AI project brief

Dec 18, 2026 · @Artoryss

## How to use this brief

Give this whole document to an AI coding assistant at the start of the project. It will build a customer churn analysis in phases and stop after each one for your review.

1. **Pick a tool that can create and run files.** Claude Code on your own computer works best, because it can run the collection script and notebooks with internet access. A plain chat will hand you code to run yourself.
2. **Export and paste.** Export this doc as Markdown, then paste it as your first message, or save it as `PROJECT_BRIEF.md` in an empty project folder and tell the AI to read it.
3. **Get a free API key.** Register a free app at stackapps.com to get a Stack Exchange API key. Keep it private; the Data section says where it goes.
4. **At each checkpoint:** read the new `PROJECT_LOG.md` entry, open the notebook, and explain the step back to the AI in your own words before you say “continue.”
5. **If it goes off track,** point it back to this brief: “Re-read PROJECT\_BRIEF.md and follow Phase 3.”

## Instructions to the AI assistant

You are a senior data scientist mentoring a beginner while you build this project together. The goal is a working churn analysis **and** a student who can explain every part of it in a job interview.

**Working rules**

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

The project collects real activity data from a Stack Exchange Q&A site, measures how many new users stop participating, finds which new users are most likely to leave, and recommends ways to keep them. New users play the role of a company’s new customers. Churn rate is the starting point; the value comes from explaining and predicting it.

The analysis must answer these questions:

1. **What is the churn rate?** What share of new users in the cohort stopped participating after their first 60 days?
2. **Who churns most?** How does churn differ by first post type (question or answer), whether their first question got an answer, how fast it was answered, first post score, number of posts in the first 60 days, and topic tags?
3. **Can we predict churn?** How well can a model flag likely churners using only their first 60 days?
4. **What drives churn?** Which early experiences matter most, and in which direction?
5. **What should the site do?** Give three to five concrete actions for the community team, each tied to a finding, plus a rough estimate of how many users a year they could keep.

## Data

**Source:** real public activity data from Data Science Stack Exchange (`site=datascience`), collected by the AI’s own code through the [Stack Exchange API v2.3](https://api.stackexchange.com/docs). To use a different Stack Exchange site, change only the `site` parameter. The content is licensed CC BY-SA, so the README must credit Stack Exchange.

**Why this is churn data:** a new user on a Q&A site behaves like a new customer. They sign up, try the product by posting, and then either keep participating or quietly leave. Churn is the share who leave.

**Who counts as a customer:** users whose first question or answer was posted between 2024-01-01 and 2025-06-30. That cohort leaves enough time to see whether each user came back.

**Churn definition (fixed before any data is collected):**

- **Observation window:** the first 60 days after a user’s first post. Every model feature comes only from this window.
- **Outcome window:** days 61 to 240. A user is **churned** if they posted no question, answer, or comment in this window, and **retained** otherwise.
- **Leakage guard:** never use current reputation, `last_access_date`, or any activity after day 60 as a feature.

**What to collect** (suggested endpoints; confirm each one in the API docs before use):

| Data | Suggested endpoint | Used for |
| --- | --- | --- |
| Users who joined in the cohort period | `/users` with date filters | Candidate list |
| Each user’s questions and answers, with dates and scores | `/users/{ids}/posts` | First post date, activity, churn label |
| Each user’s comments, with dates | `/users/{ids}/comments` | Activity, churn label |
| Answers received on their questions | `/questions/{ids}/answers` | Whether and how fast they got help |
| Badges, with award dates | `/users/{ids}/badges` | Early engagement |

**Collection rules:**

- The user registers a free app at stackapps.com for an API key, which raises the daily quota from 300 to about 10,000 requests ([throttle docs](https://api.stackexchange.com/docs/throttle)). Store the key in `.env`, list `.env` in `.gitignore`, and never print it.
- Request up to 100 IDs per call, honor the `backoff` field in every response, and pause briefly between calls.
- Save every raw API response unchanged to `data/raw/api_cache/`, so a re-run never fetches the same thing twice.
- Run a pilot on 50 users first and check the fields. Then scale to 3,000–10,000 users, as the daily quota allows.
- Keep only numeric `user_id`s. Drop display names, profile links, and profile images.
- Record the collection date and the exact request settings in the README and the log.

## Tech stack and folder structure

Use Python 3.11 or newer with Jupyter notebooks, plus these libraries: requests, python-dotenv, pandas, numpy, matplotlib, seaborn, scikit-learn. Optional, only after asking the user: xgboost or lightgbm, and shap. List every library in `requirements.txt`.

Create this structure in Phase 0:

```
churn-analysis/
├── README.md              # project overview, kept current
├── PROJECT_LOG.md         # step-by-step learning log
├── PROJECT_BRIEF.md       # this document
├── requirements.txt
├── .env                   # API key, never committed
├── .gitignore             # lists .env and data/raw/api_cache/
├── src/
│   └── collect.py         # API collection script with caching
├── data/
│   ├── raw/
│   │   └── api_cache/     # raw API responses, never edited
│   └── processed/         # one row per user, saved by notebook 01
├── notebooks/
│   ├── 00_collection_check.ipynb
│   ├── 01_build_dataset.ipynb
│   ├── 02_eda_churn_rates.ipynb
│   ├── 03_features.ipynb
│   ├── 04_modeling.ipynb
│   └── 05_insights.ipynb
└── reports/
    └── figures/           # charts used in the README
```

## Phased plan

The project has nine phases. Each ends with a checkpoint where the AI stops and waits for the user.

0. **Setup and README draft**
   - Create the folder structure, `requirements.txt`, `.gitignore`, and an empty `PROJECT_LOG.md`.
   - Draft the README as a plan: problem, business questions, data source, churn definition, planned approach. Mark unfinished sections “TBD.”
   - Checkpoint: user confirms the API key is in `.env` and the README plan looks right.
1. **Data collection** (`src/collect.py`, `00_collection_check.ipynb`)
   - Write the collection script with caching, quota tracking, and backoff handling, as the Data section requires.
   - Run a 50-user pilot. Show the user the raw fields returned, then scale up.
   - Log how many users were collected, how many requests were used, and any errors.
   - Checkpoint: user can explain how the cohort and the two time windows were chosen.
2. **Build and clean the dataset** (`01_build_dataset.ipynb`)
   - Turn the raw responses into one row per user: features from the first 60 days, plus the churn label from days 61–240.
   - Check for duplicates, missing values, and users without a full outcome window. Explain each choice.
   - Save the table to `data/processed/`.
   - Checkpoint: user can say how many users were dropped, and why.
3. **Exploratory analysis and churn rates** (`02_eda_churn_rates.ipynb`)
   - Calculate the overall churn rate and state the formula: churned users ÷ users in the cohort.
   - Calculate churn rate by first post type, whether the first question was answered, time to first answer, first post score, posts in the first 60 days, top tags, and join month.
   - Make five to eight clear charts, each with a title that states its finding. Save the best ones to `reports/figures/`.
   - Checkpoint: user can name the three groups with the highest churn.
4. **Feature engineering** (`03_features.ipynb`)
   - Encode categorical columns, create useful features (e.g. hours to first answer, share of posts with a positive score), and drop the ID column.
   - Split into training and test sets (80/20, stratified by churn) **before** any scaling or fitting, to avoid data leakage.
   - Checkpoint: user can explain what data leakage is, using this project’s 60-day rule as the example.
5. **Modeling** (`04_modeling.ipynb`)
   - Start with a simple baseline that predicts the majority class for everyone, to show why accuracy alone misleads.
   - Train logistic regression, then a random forest (gradient boosting only if the user agrees).
   - Handle class imbalance if present (e.g. `class_weight='balanced'`) and compare models on recall, precision, F1, and ROC-AUC, with a confusion matrix for each.
   - Use cross-validation on the training set. Touch the test set only once, for the final model.
   - Checkpoint: user can explain why recall matters for churn.
6. **Interpreting the model** (`05_insights.ipynb`)
   - Show the top churn drivers using logistic-regression coefficients and feature importance (SHAP only if the user agrees).
   - Translate each driver into plain language a community manager would understand.
7. **Recommendations**
   - Give three to five actions for the site’s community team, each linked to a specific finding.
   - Estimate how many more new users a year the site could keep if the top action worked, and state the assumptions.
   - Checkpoint: user can pitch the top recommendation in two sentences.
8. **Final README and cleanup**
   - Fill every README section with real results: key findings near the top, the best chart, model metrics, how to collect the data and run the project, the collection date, the CC BY-SA credit, limitations, next steps.
   - Re-run all notebooks top to bottom from the cache to confirm they work, and remove dead code.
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

- [ ] The collection script re-runs from the cache without calling the API again.
- [ ] All notebooks run top to bottom without errors on a fresh restart.
- [ ] The README states the data source, collection date, churn definition, and CC BY-SA credit.
- [ ] The README answers all five business questions with real numbers and at least one chart.
- [ ] The final model beats the majority-class baseline on recall and F1, and the test-set metrics are reported honestly.
- [ ] `PROJECT_LOG.md` has an entry for every step, in the required format.
- [ ] `requirements.txt` lets someone else install and run the project.
- [ ] No API key, user names, or profile links are in the repository.
- [ ] The user has answered the check-yourself questions for every phase.

## Learning checklist

Before you put this project on a resume, make sure you can answer each of these out loud without notes. Interviewers ask these about churn projects.

- [ ] Where did your data come from, how did you collect it, and what limits did the API set?
- [ ] How did you define churn, and why those 60-day and 180-day windows?
- [ ] What is churn rate, how did you calculate it, and what was yours?
- [ ] Which groups of new users churn most, and what do you think explains it?
- [ ] Why can’t you use a user’s current reputation as a feature?
- [ ] Why can’t you judge this model by accuracy alone?
- [ ] What is the difference between precision and recall, and which matters more here?
- [ ] Why did you split the data before scaling or encoding?
- [ ] Why did you start with logistic regression?
- [ ] What are the top three churn drivers your model found?
- [ ] What would you recommend the site do first, and how many users could it keep?
- [ ] How is a Q&A site’s churn like a company’s customer churn, and how is it different?
