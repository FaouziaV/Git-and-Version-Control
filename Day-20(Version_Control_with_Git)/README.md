# Hexaware Day 20 – Version Control with Git

Complete solutions for **Set 1, Set 2 and Set 3**, arranged in separate folders. There is one common README for all assignments. Each set includes a runnable local Git demonstration, written deliverables and execution evidence.

> Git hosting actions such as creating a real GitLab/GitHub fork, opening a live pull request, adding reviewer comments and attaching screenshots require the student's own account and repository permissions. The pack provides PR text, review comments, checklists and local bare-remote simulations; it does not pretend to create a real hosted PR.

## Folder structure

```text
Hexaware_Day20_Git_Assignment_Solutions/
├── Set1_Payments_Service_Repository/
│   ├── run_demo.py
│   ├── pull_request.md
│   ├── review_comments.md
│   ├── conflict_notes.md
│   └── deliverables/execution_evidence.txt
├── Set2_Healthcare_Reporting_Repository/
│   ├── run_demo.py
│   ├── conflict_notes.md
│   ├── branching_strategy.md
│   └── deliverables/execution_evidence.txt
├── Set3_Retail_Pricing_Engine_Repository/
│   ├── run_demo.py
│   ├── pull_request.md
│   ├── pr_review_checklist.md
│   ├── conflict_notes.md
│   ├── branching_strategy.md
│   └── deliverables/execution_evidence.txt
├── common/git_demo_utils.py
└── README.md
```

## Prerequisites

- Git installed and available as `git` in the terminal.
- Python 3.9 or later.
- Windows PowerShell, Command Prompt, macOS Terminal or Linux shell.

Check installation:

```bash
git --version
py --version
```

The demos use only Python's standard library and Git; no `pip install` is required.

## Run the assignment demonstrations

Run each script from its own folder. From the project root:

```bash
cd Set1_Payments_Service_Repository
py run_demo.py
cd ..

cd Set2_Healthcare_Reporting_Repository
py run_demo.py
cd ..

cd Set3_Retail_Pricing_Engine_Repository
py run_demo.py
cd ..
```

Each script creates temporary local repositories (including local bare remotes), performs the Git operations, and writes its evidence to that set's `deliverables/execution_evidence.txt`. Temporary repositories are removed after the script finishes; the evidence remains in the assignment folder.

---

# Set 1 – Payments Service Repository

## Scenario
Four developers share a payments repository. Features are developed on short-lived branches and merged after review.

## Task solutions

### 1. Initialise repository, identity, ignore rules and meaningful commits

```bash
mkdir payments-service
cd payments-service
git init -b main
git config user.name "Your Name"
git config user.email "you@example.com"
```

Example `.gitignore`:

```gitignore
__pycache__/
.venv/
.env
.pytest_cache/
*.pyc
```

Make logical commits, not one giant commit:

```bash
git add .gitignore
git commit -m "chore: add Python gitignore"
git add README.md
git commit -m "docs: add project overview"
git add payments.py
git commit -m "feat: add refund validation"
git add tests.py
git commit -m "test: add refund validation tests"
git add requirements.txt
git commit -m "build: add dependency manifest"
```

### 2. Feature branch, push and pull request

```bash
git switch -c feature/refund-validation
git add .
git commit -m "feat: enforce refund window"
git push -u origin feature/refund-validation
```

Create a pull request in GitLab/GitHub from `feature/refund-validation` into `main`. Use the supplied `pull_request.md` as the description.

### 3. Peer review

Use `review_comments.md` for five written review comments: naming, boundary logic, error handling, tests and readability. Add equivalent comments to the actual hosted PR and record the review outcome.

### 4. Three-file merge conflict

Create two branches from the same base. Edit the same lines in `payments.py`, `refund_rules.py` and `tests.py` on both branches. Merge one into the other:

```bash
git switch main
git merge feature/parallel-a
git status
```

Resolve each `<<<<<<<`, `=======`, `>>>>>>>` section manually, test, then:

```bash
git add payments.py refund_rules.py tests.py
git commit -m "merge: resolve three-file payment conflict"
```

The script reproduces and resolves this conflict automatically. See `conflict_notes.md`.

### 5. Stash unfinished work for a hotfix

```bash
git stash push -m "WIP: unfinished documentation"
git add .
git commit -m "fix: handle urgent payment validation issue"
git stash pop
```

If `stash pop` causes a conflict, resolve it and commit the restored work.

### 6. Recover a commit using reflog

```bash
git reflog
git reset --hard HEAD~1
git reflog
git reset --hard <lost-commit-hash>
```

In a real recovery, identify the correct commit hash from reflog before resetting. Avoid running cleanup commands such as `git gc` before recovery.

## Set 1 deliverables
- Repository setup and five logical commits.
- Feature branch and push commands.
- Pull-request description.
- Five peer review comments.
- Three-file conflict and resolution notes.
- Stash/hotfix/restore demonstration.
- Reflog recovery demonstration.
- Local Git execution evidence.

---

# Set 2 – Healthcare Reporting Repository

## Scenario
A healthcare analytics team maintains a reporting codebase. Stability and release history are important.

### 1. Clone, develop branch and feature branch

```bash
git clone <supplied-repository-url>
cd <repository>
git switch -c develop
git push -u origin develop
git switch -c feature/monthly-discharge-summary
```

The demo creates a local bare repository to act as the supplied remote, then clones it.

### 2. Conventional commits and amend

Use `type: short summary`:

```bash
git add .
git commit -m "feat: add monthly summary"
git add .
git commit -m "test: cover empty monthly summary"
git commit --amend -m "feat: implement monthly discharge summary"
```

Amend only commits that have not been shared. If a commit has already been pushed and others may have based work on it, coordinate before rewriting history.

### 3. Rebase and compare merge styles

Bring the latest `develop` changes into the feature branch:

```bash
git switch develop
git pull origin develop
git switch feature/monthly-discharge-summary
git rebase develop
```

**Merge commit:**

```bash
git switch develop
git merge --no-ff feature/monthly-discharge-summary
```

A merge commit records the integration point and preserves the branch topology.

**Fast-forward:**

```bash
git switch develop
git merge --ff-only feature/ff-example
```

Fast-forward moves the branch pointer forward when no divergent commit requires a merge commit.

Compare:

```bash
git log --oneline --graph --decorate --all
```

### 4. Three-file conflict

The demo creates parallel edits to `report.py`, `monthly.py` and `tests_monthly.py`. Resolve the conflicts based on the report contract and test requirements. See `conflict_notes.md`.

### 5. Tag a release and revert a faulty shared commit

```bash
git tag -a v1.0.0 -m "Healthcare reporting release v1.0.0"
git push origin v1.0.0
git revert <faulty-commit-hash>
git push origin develop
```

**Why revert instead of reset?** `git revert` creates a new commit that reverses the faulty change while preserving shared history. `git reset` moves a branch pointer and can rewrite history, disrupting collaborators on a shared branch.

### 6. Branching strategy

See `branching_strategy.md`. The recommendation is trunk-based development with short-lived feature branches, protected main and reliable CI, while retaining release branches only when a supported release needs maintenance.

## Set 2 deliverables
- Clone and branch workflow.
- Conventional commits and amended message.
- Rebase onto latest develop.
- Merge-commit and fast-forward examples.
- Three-file conflict notes.
- Annotated `v1.0.0` release tag.
- Revert of a faulty shared commit.
- Branching-strategy recommendation.
- Local Git execution evidence.

---

# Set 3 – Retail Pricing Engine Repository

## Scenario
A retail technology team ships weekly pricing rules and needs the main branch to remain deployable.

### 1. Fork, clone and sync upstream

On GitHub/GitLab, use **Fork** to create your own copy. Then:

```bash
git clone <your-fork-url>
cd <repository>
git remote rename origin fork
git remote add upstream <original-repository-url>
git fetch upstream
git switch main
git merge --ff-only upstream/main
git push fork main
```

The demo uses local bare repositories to simulate the upstream project and fork.

### 2. Feature branch, commits and pull request

```bash
git switch -c feature/festival-discount
git add festival.py
git commit -m "feat: add festival discount rule"
git add tests_festival.py
git commit -m "test: cover festival discount"
git push -u fork feature/festival-discount
```

Open a PR from your fork's feature branch to the upstream repository. Use `pull_request.md`.

### 3. Peer review

Complete `pr_review_checklist.md`. It includes correctness, tests, security, readability, compatibility and maintainability. Record review outcomes on the hosted PR.

### 4. Three-file conflict from parallel PRs

The demo creates two PR branches editing `pricing.py`, `festival.py` and `tests_festival.py`. Merge the branches locally, resolve the three conflicts, run tests and record the decision in `conflict_notes.md`.

### 5. Stash, cherry-pick and bisect

**Stash:**

```bash
git stash push -m "WIP pricing experiment"
git stash pop
```

**Cherry-pick:**

```bash
git switch maintenance/price-hotfix
git cherry-pick <hotfix-commit-hash>
```

Cherry-pick applies the change introduced by one commit onto the current branch as a new commit.

**Bisect:**

```bash
git bisect start
git bisect bad
git bisect good <known-good-commit>
git bisect good   
git bisect reset
```

`git bisect` performs a binary search through commit history. It requires a known good commit and a known bad commit, plus a repeatable way to identify whether each checked-out revision contains the bug.

### 6. GitFlow versus trunk-based development

See `branching_strategy.md`. For weekly pricing changes, trunk-based development is recommended: small changes, short-lived branches, required reviews, automated tests and feature flags. GitFlow is more suitable when multiple release lines and formal release hardening are required.

## Set 3 deliverables
- Fork/upstream remote setup and sync.
- Feature branch, commits and PR description.
- Six-point peer review checklist.
- Three-file parallel-PR conflict and resolution.
- Stash and cherry-pick demonstrations.
- Git bisect demonstration.
- GitFlow versus trunk-based comparison and recommendation.
- Local Git execution evidence.

---

## Final submission checklist

### Set 1 – Payments Service
- [ ] Push branch and open actual hosted PR.
- [ ] Add five comments to the hosted PR.
- [ ] Capture repository graph and PR screenshots.
- [ ] Include the generated execution evidence.

### Set 2 – Healthcare Reporting
- [ ] Use the supplied repository URL if your trainer provided one.
- [ ] Push branches and tag to the actual remote.
- [ ] Capture merge graph, conflict resolution and tag.
- [ ] Include the generated execution evidence.

### Set 3 – Retail Pricing Engine
- [ ] Fork the actual upstream repository.
- [ ] Push feature branch and open actual PR.
- [ ] Complete review checklist and capture screenshots.
- [ ] Include bisect output and generated execution evidence.
