## Step 1: Initialize Git and read the brief — Phase 0, 2026-12-18

**What we did:** Ran git init, read PROJECT_BRIEF.md, searched for AGENTS.md, and inspected the existing file names and ignore rules without reading .env.

**Why:** Establish version control and understand the requested phase before changing files.

**How it works:** `git init` creates repository metadata. `Get-Content -LiteralPath PROJECT_BRIEF.md` reads the plan. `rg --files -g AGENTS.md` searches for local instructions.

**Results:** Git reported an initialized empty repository. No workspace AGENTS.md was found. Existing files included .env, an empty .gitignore, and PROJECT_BRIEF.md. Python reported 3.14.2.

**Problems and fixes:** The sandbox denied the initial write to .git. Retrying through the approved escalation succeeded.

**Concepts to know:** A repository records changes once files are committed. An ignored file remains local and is excluded from ordinary Git staging.

**Check yourself:** Why should .env stay outside version control?

## Step 2: Draft the plan and scaffold — Phase 0, 2026-12-18

**What we did:** Drafted README.md before creating the scaffold, listed the specified libraries and Jupyter, added ignore rules, and created the directories, collector placeholder, and six notebook placeholders. Preserved the existing .env.

**Why:** Make the intended analysis reviewable before collecting data. Placeholders establish the required structure without implementing later phases.

**How it works:** `Path(p).parent.mkdir(parents=True, exist_ok=True)` creates parent folders. `Path(p).write_text(s, encoding='utf-8')` writes text files. `nbformat: 4` identifies the notebook format. `data/raw/api_cache/` in .gitignore excludes raw responses.

**Results:** README results remain TBD. No collection, dependency installation, notebook execution, or model training was performed. Verification results are recorded in the next entry.

**Problems and fixes:** An initial tool script had a quoting error before execution. The next file-writing attempt hit a Unicode encoding error in the Windows text pipeline. Retried using ASCII-escaped JSON to preserve Unicode safely and rewrite the incomplete README.

**Concepts to know:** A scaffold is the initial file structure. A feature is an input to a model. Leakage occurs when a feature includes information unavailable at prediction time.

**Check yourself:** Which days supply features, and which days determine churn? Why does registration date alone fail to establish the first-post cohort?

## Step 3: Verify setup and stop at checkpoint — Phase 0, 2026-12-18

**What we did:** Checked Git status, ignore rules, notebook JSON, and the cache directory.

**Why:** Confirm the scaffold exists and sensitive files are excluded before review.

**How it works:** `git status --short` lists untracked project files. `git check-ignore .env data/raw/api_cache/example.json` checks exclusions without reading secrets. `json.loads(...)` parses each notebook. `Path(...).is_dir()` checks the cache folder.

**Results:** Git listed the scaffold as untracked. Both .env and an example cache path were ignored. All six notebook files parsed as valid JSON. The API cache directory exists. No commit was created. Phase 0 is complete and Phase 1 has not started.

**Problems and fixes:** None during verification. Notebook execution and dependency compatibility remain untested because these are setup placeholders.

**Concepts to know:** Valid JSON means the notebook file can be parsed, but does not prove any analysis has run. A checkpoint gives the user a chance to review the plan before further work.

**Check yourself:** Does the README match the analysis you intend to build? Have you placed your API key in .env without sharing it in chat?

## Step 4: Verify the environment before committing - Phase 0, 2026-12-18

**What we did:** Created .venv and verified the user-installed packages and Git exclusions.

**Why:** Isolate dependencies and keep local secrets and raw responses out of Git.

**How it works:** `python -m venv .venv` creates an isolated interpreter. `python -m pip check` checks installed dependency constraints. `git check-ignore` verifies excluded paths.

**Results:** All eight requirements were installed. pip reported no broken requirements. Git ignored the environment, .env and cache probe. The .env file was empty.

**Problems and fixes:** The initial pip download failed with DNS error 11001. The user installed the requirements before verification.

**Concepts to know:** A virtual environment keeps one project's packages separate from other projects.

**Check yourself:** Why exclude .venv from Git when requirements.txt belongs in Git?

## Step 5: Switch to the Telco sample - Phase 0, 2026-12-18

**What we did:** Replaced the Stack Exchange plan with the revised brief, removed the uncommitted pilot and its cache, and prepared the Telco notebooks. Steps 1-4 describe the retired setup.

**Why:** The revised goal is to understand subscription cancellations and revenue at risk. The supplied sample directly records churn, contracts and charges. Forum inactivity was a proxy and could not tell us what a customer paid.

**How it works:** `git status --short` distinguished the revised brief from pilot edits. `Get-Content data/raw/*.csv -TotalCount 1` checked the required headers. `data/raw/*.csv` and `data/processed/*.csv` keep customer files local.

**Results:** All required fields are present. Removed 16 cached responses and the manifest, collector, compiled copy and collection notebook. The project now uses five notebooks and six direct dependencies.

**Problems and fixes:** None. The original CSV stays untouched.

**Concepts to know:** A proxy stands in for an event we cannot observe directly. The Telco target is the supplied Yes/No label.

**Check yourself:** Why can monthly charges help estimate revenue at risk?

## Step 6: Inspect the original CSV - Phase 1, 2026-12-18

**What we did:** After commit 5646b16, inspected the original table, customer IDs, data types, labels and missing entries.

**Why:** Blank text can escape a standard missing-value count. A duplicate ID could count one customer twice.

**How it works:** `raw = pd.read_csv(source)` reads the file. `raw.duplicated().sum()` counts repeated rows. `col.str.strip().eq("")` finds whitespace. `pd.to_numeric(raw["TotalCharges"], errors="coerce")` marks values that cannot be parsed for inspection.

**Results:** 7,043 rows, 21 columns, zero duplicate rows or repeated IDs. Churn labels were Yes and No. No parsed nulls, but 11 whitespace-only totals. All 11 belonged to customers with zero months of tenure. All nonblank totals parsed.

**Problems and fixes:** TotalCharges loaded as text. Checking whitespace separately revealed the missing entries.

**Concepts to know:** A null is a recognized missing value. Whitespace is text even when a cell appears blank.

**Check yourself:** Why did the initial null count miss 11 entries?

## Step 7: Clean and verify the export - Phase 1, 2026-12-18

**What we did:** Executed notebook 01, saved data/processed/telco_clean.csv and updated the README.

**Why:** Dropping blank totals would remove every zero-tenure customer. We assumed zero cumulative charges at zero months. Upfront fees cannot be confirmed.

**How it works:** `assert raw.loc[missing, "tenure"].eq(0).all()` checks the assumption's scope. `amounts.fillna(0.0)` fills only missing amounts. `clean.to_csv(output, index=False)` avoids an extra index column. `pd.testing.assert_frame_equal(saved, clean, check_exact=True)` verifies the saved table.

**Results:** TotalCharges became float64. Preserved 7,032 numeric amounts, filled 11 blanks, dropped zero rows and retained all 7,043 customers and 21 columns. No nulls remained. The other columns matched exactly and the raw file checksum was unchanged.

**Problems and fixes:** The Jupyter runner returned status 1 after saving all outputs, with Windows event loop and kernel transport warnings. No cell failed. Validated the saved notebook and reran all its code cells in a fresh Python process. Exit status 0 confirmed the checks passed. The original runner exit remains unexplained.

**Concepts to know:** Imputation replaces a missing value with an estimate. A type conversion changes how values are stored and need not change their amounts.

**Check yourself:** How many values were filled, how many rows were dropped, and why would a blank total at positive tenure need review?

## Step 8: Calculate churn rates - Phase 2, 2026-12-19

**What we did:** Counted churn overall and across contract, tenure, payment method, internet service and monthly charge groups.

**Why:** Comparing proportions accounts for different group sizes.

**How it works:** `customers["Churn"].eq("Yes")` marks departures. `lost / len(customers)` gives the overall rate. `pd.cut` assigns ranges. `groups.agg(churned="sum", customers="size")` counts departures and customers in each group.

**Results:** 1,869 of 7,043 customers churned (26.54%). Every breakdown reconciled to both totals. I used tenure cutoffs at 12, 24 and 48 months and charge thresholds at $50, $75 and $100 for readability.

**Problems and fixes:** The first notebook write attempts failed because btoa was unavailable and a patch targeted the same file twice. Used Python to calculate the rates and nbformat to write the notebook.

**Concepts to know:** The denominator is the population a rate describes. For a contract group, count only customers on that contract.

**Terminology clarification** In this log, a departure means a customer who churned, identified by `Churn == "Yes"`. Departures count customers who left. The churn rate divides that count by the number of customers in the group.

For example, the 0-12 months tenure group had 1,037 churned customers out of 2,186 (47.44%). The month-to-month contract group had 1,655 out of 3,875 (42.71%). The first group had fewer customers who left but a higher proportion who left. These groups overlap.

**Check yourself:** Why can a group have fewer customers who churned but a higher churn rate?

## Step 9: Compare groups visually - Phase 2, 2026-12-19

**What we did:** Ran all nine code cells in notebook 02 using the project Python environment, embedded outputs, saved five charts and updated the README.

**Why:** A consistent scale and counts make it easier to compare rates across groups of different sizes.

**How it works:** `ranking.nlargest(3, "Rate")` ranks the unrounded proportions. `ax.axvline(overall, ...)` marks the overall rate. `fig.savefig(path, dpi=145)` exports each chart.

**Results:** The three highest rates were 0-12 months of tenure (47.44%), electronic check (45.29%) and month-to-month contracts (42.71%). Fiber optic led internet categories at 41.89%. Monthly charges of $75 to $99.99 led price bands at 37.25%. All five breakdowns reconciled to 7,043 customers and 1,869 departures.

**Problems and fixes:** Matplotlib interpreted two dollar signs as math. Disabled math parsing for titles and reran the notebook cells.

**Concepts to know:** Overlapping segments share customers. One customer can pay by electronic check and have a month-to-month contract.

**Check yourself:** Which three groups had the highest rates? Why should we avoid adding their departure counts?

## Step 10: Reserve the test customers - Phase 3, 2026-12-19

**What we did:** Added a reusable split function in src/features.py and ran it in notebook 03.

**Why:** Reserve customers for an independent final evaluation while keeping similar churn proportions.

**How it works:** `customers.drop(columns=["customerID", "Churn"])` excludes the identifier and outcome. `test_size=0.2` reserves a fifth. `stratify=target` preserves class proportions. `random_state=42` repeats the split given the same input order.

**Results:** Training had 5,634 customers and 1,495 departures. Test had 1,409 and 374. Both rates round to 26.54%. Unique customers and disjoint row indices confirmed no overlap.

**Problems and fixes:** None.

**Concepts to know:** Stratification distributes the outcome classes proportionally. A holdout is reserved for final evaluation.

**Check yourself:** Why keep customerID out of the predictors?

## Step 11: Prepare numeric inputs - Phase 3, 2026-12-19

**What we did:** Added tenure bands and a count of active services. Encoded categories and scaled numeric features using the training data.

**Why:** Bands can reveal shifts at different stages of tenure. The count summarizes service use, though it overlaps with individual service indicators.

**How it works:** `pd.cut` assigns the previous tenure bands. `rows[yes_services].eq("Yes").sum(axis=1)` counts enabled options before adding internet. `OneHotEncoder(handle_unknown="ignore", sparse_output=False)` creates category indicators. `preprocessor.fit_transform(X_train)` learns settings on training customers.

**Results:** Executed the notebook cells in the project Python environment and validated the saved structure. All 5,634 training rows produced 50 finite numeric columns. Service counts ranged from 1 to 9. The scaler matched training means, including a monthly bill of 64.93 rounded to cents.

**Problems and fixes:** None. Feature timing relative to cancellation remains unknown.

**Concepts to know:** Leakage happens when information outside the training sample or unavailable at prediction time influences learning. Cross-validation requires fresh preprocessing within each training fold.

**Check yourself:** What would leak if we standardized monthly charges using all 7,043 customers?

## Step 12: Compare models on training customers - Phase 4, 2026-12-19

*Historical run. See Step 22 for the current scikit-learn 1.8.0 results.*

**What we did:** Compared an always-stay rule, balanced logistic regression and a balanced random forest in notebook 04. Chose highest recall before running the comparison, with F1 for ties and a 0.50 cutoff.

**Why:** Catching departures was the priority. No outreach budget was supplied. The forest used 200 trees with a minimum of five customers per leaf to limit very small groups.

**How it works:** `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` keeps class proportions similar. `make_pipeline` refits preprocessing within each fold. `cross_val_predict` scores each training customer while held out. `scores >= 0.50` creates flags.

**Results:** The baseline had 73.46% accuracy and zero recall. Logistic regression caught 1,191 of 1,495 departures (79.67%) with 1,111 false alarms. The forest caught 1,136 (75.99%) with 980 false alarms. The forest had slightly higher F1 (0.6292 versus 0.6273). Logistic regression was selected because the predeclared rule prioritized recall. It caught 55 more actual churners than random forest (1,191 minus 1,136), at the cost of 131 more false alarms (1,111 minus 980). A false alarm means predicting that a customer would leave when their actual Churn label was No. These counts are from training cross-validation, not the final test set.

**Selection tradeoff** Logistic regression's higher recall matched our chosen goal of catching more churners. Random forest had better precision and slightly better F1, so logistic regression was not best on every metric. Prioritizing recall was a modeling choice based on the brief, without outreach costs or a budget. A business that places a higher cost on unnecessary contacts could prefer a different model or cutoff. The 131 is a net difference in false-alarm counts, not necessarily 131 specific customers flagged only by logistic regression.

**Problems and fixes:** None. Baseline precision is undefined with no flags and shown as zero by convention.

**Concepts to know:** Recall is the fraction of departures caught. Precision is the fraction of flags that were correct.

**Check yourself:** How can a rule be 73.46% accurate and miss every departure?

## Step 13: Evaluate the selected pipeline - Phase 4, 2026-12-19

**What we did:** Fitted logistic regression on all 5,634 training customers and evaluated it once on 1,409 test customers. Updated the README and notebook.

**Why:** A reserved sample gives a separate check after model selection.

**How it works:** `clone(models[winner])` starts with an unfitted pipeline. `final_model.fit(X_train, y_train)` learns from the training set. `final_model.predict_proba(X_test)[:, 1]` scores churn. `evaluate(y_test, test_scores)` calculates metrics and the confusion matrix.

**Results:** 296 correct flags, 298 false alarms, 78 missed departures and 737 correct stay predictions. Recall was 79.14%, precision 49.83%, F1 0.6116, ROC-AUC 0.8419 and accuracy 73.31%. Checked the saved metrics against the confusion matrix and validated notebook 04.

**Problems and fixes:** None. Dates are unavailable, so prediction before cancellation still needs separate validation.

**Concepts to know:** A false negative is a missed departure. A false positive is a customer who stayed despite a flag.

**Confusion matrix and hypothesis-testing analogy**

Here, positive means predicting churn. For this analogy only, take the null hypothesis to mean the customer stays.

| Model predicts | Customer actually | Classification result | Hypothesis-testing analogy |
| --- | --- | --- | --- |
| Leaves | Leaves | True positive | Correctly reject the null |
| Leaves | Stays | False positive | Type I error |
| Stays | Leaves | False negative | Type II error |
| Stays | Stays | True negative | Correctly fail to reject the null |

The confusion matrix counts these outcomes. Our classifier does not run a formal hypothesis test for each customer. Its 0.50 prediction cutoff is not a statistical significance level such as 0.05.

**Check yourself:** Why might recall matter more than accuracy here? How many customers who stayed would receive outreach if every flag triggered a call?

## Step 14: Clarify the missing-total example - Review, 2026-12-21

**What we did:** Rechecked the original CSV and clarified the Phase 1 learning question.

**Why:** The question about a blank total at positive tenure could sound like an actual issue found in the data.

**How it works:** `str.strip().eq("")` finds blank totals. `tenure.gt(0)` identifies positive tenure. Combining those conditions checks whether any customer satisfies both.

**Results:** All 11 blank totals had zero months of tenure. Zero blank totals had positive tenure. The positive-tenure example was hypothetical. If such a row existed, a zero replacement would need investigation because charges may already have accumulated.

**Problems and fixes:** Ambiguous wording in the learning question. Marked it as hypothetical.

**Concepts to know:** Tenure measures elapsed months as a customer. Contract describes the current agreement type, such as month-to-month, one year or two years. A long-standing customer can still have a month-to-month contract.

**Check yourself:** Could a customer have 36 months of tenure and a month-to-month contract?

## Step 15: Document dataset meanings - Review, 2026-12-21

**What we did:** Added DATASET.md and linked it from the README. Recorded the user's requirement in the project brief for future data work.

**Why:** Column names alone may not explain what a value represents.

**How it works:** The dictionary lists each raw field, category or unit, cleaning treatment and derived feature. It explains tenure versus contract, departures, scaling and category indicators.

**Results:** All 21 source columns are documented. Derived features and measurement limitations are included.

**Problems and fixes:** The CSV does not specify a senior age threshold, reporting dates or currency metadata. The dictionary marks these gaps.

**Concepts to know:** A data dictionary explains the meaning and representation of each field.

**Check yourself:** Where would you look to learn what service_count includes?

## Step 16: Explain split_customers() in the notebook - Review

**What we did:** Replaced the vague phrase 'the helper' in notebook 03 with the function name and a plain-English explanation.

**Why:** A reader should understand which code performs the split and what it returns.

**How it works:** `split_customers()` separates the churn answers, excludes the identifier from inputs, and returns training and test inputs and answers. The notebook explains the 80/20 split, stratification and random seed.

**Results:** Updated the explanatory Markdown and verified the saved notebook parses. Executable code and existing results were preserved.

**Problems and fixes:** None.

**Concepts to know:** X contains model inputs. y contains the answers used to train or evaluate the model.

**Check yourself:** What is the difference between X_train and y_train?

## Step 17: Explain five-fold stratified cross-validation - Review, 2026-12-21

*Historical run. See Step 22 for the current scikit-learn 1.8.0 results.*

**What we did:** Documented how notebook 04 compared models using five-fold stratified cross-validation within the training set.

**Why:** Each validation prediction should concern a customer excluded from that round's fitting. Rotating the validation group reduces dependence on one split. A separate test set checks the selected model after selection.

**How it works:** `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` divides the 5,634 training customers into five groups with similar churn proportions. In each round, four groups train the pipeline and the fifth validates it. `cross_val_predict(..., method="predict_proba")` gives each customer one prediction from a round that excluded them. Each pipeline refits its encoder and scaler using that round's training groups. Metrics pool the validation predictions from all rounds.

**Results:** Cross-validation recall was 79.67% for logistic regression and 75.99% for random forest. The preselected recall rule chose logistic regression. A fresh pipeline then fitted all 5,634 training customers. The separate 1,409 test customers were used once for final evaluation, yielding 79.14% recall.

**Problems and fixes:** None. This entry clarifies the existing method and does not rerun models.

**Concepts to know:** A validation fold is a temporary held-out portion of the training set used to compare models. The test set stays outside cross-validation and model selection. Repeatedly choosing models based on test scores would make those scores less independent.

**Illustrative example:** With 100 fictional customers, reserve 20 for testing and split the other 80 into five groups of 16. Suppose the 80 contain 20 churners. Stratification can put four churners in each group. Each round fits 64 customers and validates on 16. After five rounds, each of the 80 has one validation prediction. Select the model, fit it on all 80, then evaluate on the reserved 20. These example counts are illustrative, not project results.

**Check yourself:** Which customers help choose the model? Why should the test customers remain outside that choice?

## Step 18: Explain recall, precision and F1 - Review, 2026-12-22

**What we did:** Added a fictional 100-customer example and real test calculations to the modeling notebook.

**Why:** Recall and precision use different denominators. A shared example makes that difference clear.

**How it works:** Recall divides correct flags by actual churners. Precision divides correct flags by all flags. F1 is their harmonic mean. The example catches 15 of 20 churners and flags 30 customers in total.

**Results:** Example recall is 75%, precision 50%, F1 0.60 and accuracy 80%. These are illustrative. Project test recall remains 79.14%, precision 49.83% and F1 0.6116. Code and saved model outputs were preserved.

**Problems and fixes:** None.

**Concepts to know:** A missed churner lowers recall. A false alarm lowers precision. F1 falls when either precision or recall is low.

**Check yourself:** Why does flagging everyone give perfect recall without perfect precision?

## Step 19: Refit the selected model for interpretation - Phase 5, 2026-12-23

*Historical run. See Step 22 for the current scikit-learn 1.8.0 results.*

**What we did:** Recreated the balanced logistic regression objective in notebook 05 with NumPy and training rows only.

**Why:** Notebook 04 saved performance metrics but no fitted coefficients. We need weights to explain the scores.

**How it works:** `rng.permutation(indices)` shuffles each class using seed 42. `pd.get_dummies` encodes categories. `np.linalg.solve(hessian, gradient)` calculates each Newton update. The intercept is unpenalized.

**Results:** Matched Phase 3's 5,634 training customers, 1,495 churners, 50 inputs, four tenure group sizes and mean monthly bill of 64.93. The fit met the gradient tolerance. No test predictions were made.

**Problems and fixes:** Windows Application Control blocked scikit-learn's _openmp_helpers in Python 3.14 and _seq_dataset and _vector_sentinel in an isolated Python 3.12 installation. Used pandas and NumPy in .venv/phase5 instead. The optimizer differs from Phase 4, so exact weight equality is unverified. The optional forest comparison was unavailable.

**Concepts to know:** A coefficient is a weight learned during training. Its sign tells how that term affects the score.

**Check yourself:** Why compare two contract weights when switching contract categories?

## Step 20: Rank and explain features - Phase 5, 2026-12-23

*Historical run. See Step 22 for the current scikit-learn 1.8.0 results.*

**What we did:** Ranked grouped contributions in notebook 05 and summarized them in the README.

**Why:** A field can appear in several indicator columns. Grouping them helps compare whole fields.

**How it works:** `inputs.mul(weights)` calculates contributions. `parts - parts.mean()` compares each with its average. `centered.abs().mean()` measures typical size regardless of direction.

**Results:** The largest mean absolute contributions were tenure (0.783), internet service (0.613), monthly charges (0.597) and contract (0.581) in log-odds units. Short tenure, fiber versus DSL and monthly versus two-year contracts raised scores. Monthly charges had a negative conditional weight. Verified grouped terms summed to the original weighted input score for every training row.

**Problems and fixes:** Related service and billing fields complicate interpretation. Explained the difference between a group comparison and a conditional coefficient.

**Concepts to know:** Importance measures how much a feature influences the model. A causal effect would tell what happens after an intervention.

**Check yourself:** Why does the negative monthly charge coefficient fail to justify a price increase?

## Step 21: Restore scikit-learn in the project environment - Phase 5, 2026-12-23

**What we did:** Checked Windows Code Integrity events, tested the official 1.8.0 wheel separately, installed it in .venv and pinned the tested version in requirements.txt.

**Why:** The project needs both classifiers and the same preprocessing code for reproducible analysis.

**How it works:** `Get-WinEvent` identified the rejected extension. `python -m pip install scikit-learn==1.8.0` installed a compatible release. `python -m pip check` checked dependencies.

**Results:** Both classifiers and the project feature helper imported successfully on Python 3.14.2. No broken requirements were found.

**Problems and fixes:** The sandbox denied event log access, so an approved read retrieved the relevant records. A file-stream query used an unsupported parameter and was unnecessary. Code Integrity rejected the 1.10.0 _openmp_helpers extension under the signing policy. Version 1.8.0 loaded with the existing Windows settings.

**Concepts to know:** A version pin tells the installer which release a project has tested.

**Check yourself:** Why verify model outputs after changing the library version?

## Step 22: Reproduce the results and restore forest interpretation - Phase 5, 2026-12-23

**What we did:** Executed notebooks 01 through 05 with fresh project kernels. Restored scikit-learn in notebook 05 and updated the current metrics. The Phase 4 rerun kept the original selection rule and cutoff.

**Why:** A package change can affect model results even with the same random seed.

**How it works:** `make_preprocessor()` recreates training inputs. `logistic.coef_[0]` supplies the weights. `forest.feature_importances_` measures how much each input helped separate outcomes. We sum related indicators by field.

**Results:** Logistic validation recall remained 79.67%. Forest recall changed from 75.99% to 72.51% (1,084 caught, 841 false alarms). Logistic regression caught 107 more churners with 270 more false alarms. The same model won and its test results matched Step 13. Contract and tenure accounted for 18.72% and 17.51% of forest importance. Logistic contributions ranked tenure first at 0.786.

**Problems and fixes:** The first revised notebook 05 run referenced centered before assignment. Defined it and reran successfully. The Windows notebook runner still returned status 1 after all cells passed and the saved notebooks validated.

**Concepts to know:** Forest importance ranks how much the trees used a feature. It does not give the direction of the association.

**Check yourself:** Why record package versions alongside model scores?

## Step 23: Estimate monthly revenue exposure - Phase 6, 2026-12-23

**What we did:** Added a billing summary to notebook 04 using its final predictions. Recreated the selected logistic regression scores from the same training split because notebook outputs stored only summary counts. Kept the original model and cutoff fixed.

**Why:** A flag identifies an account for review. Some flagged customers stayed, so the full amount billed to them overstates observed churn exposure.

**How it works:** `test_scores >= 0.50` selects flagged customers. `y_test.eq(1)` identifies recorded churn. `cents[flagged & left].sum()` totals one monthly bill for each customer meeting both conditions.

**Results:** In the 1,409 test records, 594 flags represented $45,460.50 monthly. The 296 flagged churners accounted for $22,519.85 and the 298 false alarms for $22,940.65. Another 78 missed churners represented $4,695.05. Counts matched Phase 4 and the two flagged totals reconciled exactly.

**Problems and fixes:** No execution errors. The snapshot lacks dates, so these are monthly bill equivalents. No realized revenue loss or savings can be inferred.

**Concepts to know:** Exposure means the monthly charges associated with accounts potentially at risk. Actual savings require evidence that outreach changed outcomes.

**Check yourself:** Why would counting all flagged bills as losses overstate the amount associated with recorded churn?

## Step 24: Choose retention experiments - Phase 6, 2026-12-23

**What we did:** Added three proposals to notebook 05 and the README. Prioritized first-year check-ins, followed by optional contract comparisons and fiber connection checks.

**Why:** The 0-12 month group had the highest observed churn at 47.44%. A check-in targets fewer accounts than a campaign for all flags. There is no measured intervention effect yet.

**How it works:** `X_test["tenure"].le(12)` selects the first tenure band. `flagged & segment` selects the pilot audience. `flagged & segment & left` checks the historical outcomes for that audience.

**Results:** Of 323 first-year flags, 187 churned, representing $12,843.45 per month. Contract and fiber tests draw on overlapping audiences. Proposed equal random assignment to an offer or usual service and a 90-day follow-up. The pilot has not been run.

**Problems and fixes:** No errors. Because groups overlap, their charges cannot be added together.

**Concepts to know:** A control group receives usual service. Comparing outcomes by original random assignment helps measure the effect of offering a check-in.

**Check yourself:** Can you explain the first recommendation and its success measure in two sentences?

## Step 25: Present a recommendation to the CEO - Phase 6 review, 2026-12-23

> **Finding → Evidence → Recommended action → Measurement of success**
>
> What did I find? What numbers support it? What can the business change? How will we know whether the change was worth the cost?

**What we did:** Reviewed the proposal to offer contract benefits and improve online security. Practiced turning a prediction into a testable business recommendation.

**Why:** A model can help identify whom to contact. An experiment can help determine whether contacting them improves retention.

**How it works:** Identify the group, compare its churn rate with a baseline, propose one change and define the comparison before launching it. Test onboarding and contract discounts separately so we can tell which one helped.

**Results:** A two-sentence pitch for the CEO

> Customers with 0–12 months of tenure had a churn rate of 47.44%, compared with 26.54% overall. I recommend randomly offering half of flagged first-year customers a setup and billing check-in, then comparing 90-day churn and revenue after outreach costs against the half receiving usual service.

**Problems and fixes:** Tenure measures time already spent as a customer. We can change onboarding, support and contract offers. Online security accounted for 7.37% of the forest's split importance. That figure cannot tell us how many cancellations it caused or how much improving security would reduce churn. The CSV records subscription to the add-on, not its quality.

**Concepts to know:** A discount can improve retention and still lose money. Compare the extra revenue retained with all incentive and delivery costs, including discounts given to people who would have stayed anyway.

**Check yourself:** Which finding identifies the audience? Which result would convince you to expand the pilot?

## Step 26: Clean up and document the analysis - Phase 7, 2026-12-23

**What we did:** Reorganized the README around findings and the tenure chart, added limitations and reproduction steps, and documented the revenue fields in DATASET.md. Reviewed imports and removed repeated calculations and settings.

**Why:** Readers should see the size of the problem, model tradeoffs and how to test a recommendation before reading implementation details.

**How it works:** `CUTOFF = 0.50` now controls both scoring and billing. `test_matrix.loc["Left", "Flag"]` checks the revenue population against the actual confusion matrix. `centered.abs().mean()` reuses centered contributions. Notebook 05 reuses the tenure bands from the fitted preprocessing pipeline.

**Results:** README links resolve locally, the source data remains outside Git and pip check found no broken requirements.

**Problems and fixes:** The README still described future work for completed phases. Replaced the plan with the final findings and instructions.

**Concepts to know:** Reproducibility means another analyst can repeat the procedure and check the results.

**Check yourself:** Which number describes monthly bills for flagged churners, and why is that different from savings?

## Step 27: Verify and summarize the project - Phase 7, 2026-12-23

**What we did:** Ran notebooks 01 through 05 in order with a fresh project kernel for each. Checked saved outputs and independently replayed every code cell in a separate namespace per notebook.

**Why:** A fresh run catches missing setup steps and results that depend on stale variables.

**How it works:** `NotebookClient(...).execute()` runs each notebook from the first cell. `nb.validate(n)` checks the saved structure. `hashlib.sha256(raw.read_bytes()).hexdigest()` checks that the source file stayed unchanged. The replay compared the final confusion matrix with the reported counts.

**Results:** All 25 code cells ran without cell errors and regenerated five charts. Cleaning retained 7,043 customers and filled 11 blank totals. Overall churn was 26.54%. Training used 50 inputs and five-fold validation. Logistic regression led on recall. In the 1,409-customer test set it caught 296 of 374 churners, with 79.14% recall, 49.83% precision and 0.6116 F1. Always predicting stay gives zero recall and F1. Tenure led logistic contributions and contract led forest importance. Flagged churners represented $22,519.85 in monthly charges.

**Problems and fixes:** The Windows Jupyter runner returned status 1 after confirming all five notebooks and the raw checksum. The cause remains unresolved. Saved output checks and a separate Python replay both exited successfully. No deployment, savings or causal effects were tested.

**Concepts to know:** A retrospective test describes this sample. Validating on later customers would test whether the model still works over time.

**Finding → Evidence → Recommended action → Measurement of success**

Customers with 0-12 months of service had 47.44% churn versus 26.54% overall. After checking feature timing and later-cohort performance, randomly offer half of eligible flagged first-year accounts a setup and billing review. Compare 90-day churn and net revenue after costs with usual service.

**Check yourself:** What would you need to verify before using this model on future customers? How would you distinguish monthly revenue exposure from money actually saved?
