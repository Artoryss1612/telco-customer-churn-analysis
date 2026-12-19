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
