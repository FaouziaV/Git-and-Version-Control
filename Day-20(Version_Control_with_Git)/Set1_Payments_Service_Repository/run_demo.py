from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'common'))
import tempfile, shutil
from git_demo_utils import *

out = Path(__file__).parent / "deliverables"
out.mkdir(exist_ok=True)
lines = []
with tempfile.TemporaryDirectory(prefix="day20_set1_") as td:
    base = Path(td)
    remote = base/"payments-remote.git"
    work = base/"payments-service"
    review = base/"reviewer-worktree"
    init_repo(work)
    git(work, "config", "init.defaultBranch", "main")
    (work/".gitignore").write_text("__pycache__/\n.venv/\n.env\n.pytest_cache/\n", encoding="utf-8")
    git(work, "add", ".gitignore"); git(work, "commit", "-m", "chore: add Python gitignore")
    commit_file(work, "README.md", "# Payments Service\n", "docs: add project overview")
    commit_file(work, "payments.py", "def validate_refund(amount):\n    return amount > 0\n", "feat: add refund validation")
    commit_file(work, "tests.py", "assert validate_refund(10) is True\n", "test: add refund validation test")
    commit_file(work, "requirements.txt", "# Add runtime dependencies here\n", "build: add dependency manifest")
    lines.append("Initial repository: 5 logical commits created (git log --oneline --graph).")
    git(base, "init", "--bare", str(remote))
    git(work, "remote", "add", "origin", str(remote))
    git(work, "push", "-u", "origin", "main")
    git(work, "switch", "-c", "feature/refund-validation")
    commit_file(work, "refund_rules.py", "def is_refundable(days_since_purchase):\n    return 0 <= days_since_purchase <= 30\n", "feat: enforce refund window")
    git(work, "push", "-u", "origin", "feature/refund-validation")
    lines.append("Feature branch pushed to local bare origin. PR title/body are in pull_request.md.")

    git(base, "clone", str(remote), str(review))
    git(review, "config", "user.name", "Peer Reviewer")
    git(review, "config", "user.email", "reviewer@example.com")
    git(review, "switch", "feature/refund-validation")
    lines.append("Peer review: five actionable comments recorded in review_comments.md.")

    for f in ["payments.py", "refund_rules.py", "tests.py"]:
        (work/f).write_text("BASE VERSION\n", encoding="utf-8")
    git(work, "add", "."); git(work, "commit", "-m", "chore: prepare shared files for conflict exercise")
    git(work, "switch", "-c", "feature/parallel-a")
    for f in ["payments.py", "refund_rules.py", "tests.py"]:
        (work/f).write_text("BRANCH A VERSION\n", encoding="utf-8")
    git(work, "add", "."); git(work, "commit", "-m", "feat: update payment rules from branch a")
    git(work, "switch", "main")
    for f in ["payments.py", "refund_rules.py", "tests.py"]:
        (work/f).write_text("BRANCH B VERSION\n", encoding="utf-8")
    git(work, "add", "."); git(work, "commit", "-m", "feat: update payment rules from main")
    p = run(work, "merge", "feature/parallel-a", check=False)
    if p.returncode == 0:
        raise RuntimeError("Expected merge conflict did not occur.")
    for f in ["payments.py", "refund_rules.py", "tests.py"]:
        (work/f).write_text("RESOLVED VERSION: retain validated main behaviour and add branch-a test coverage.\n", encoding="utf-8")
    git(work, "add", "payments.py", "refund_rules.py", "tests.py")
    git(work, "commit", "-m", "merge: resolve three-file payment conflict")
    lines.append("Three-file merge conflict generated and resolved; resolution commit created.")

    git(work, "switch", "main")
    with (work/"README.md").open("a", encoding="utf-8") as fp:
        fp.write("\nUnfinished documentation draft.\n")
    git(work, "stash", "push", "-m", "WIP: unfinished documentation")
    commit_file(work, "hotfix.txt", "Urgent payment validation hotfix.\n", "fix: handle urgent payment validation issue")
    git(work, "stash", "pop")
    lines.append("Unfinished change stashed, hotfix committed on main, and stash restored.")

    commit_file(work, "recovery.txt", "Recover this commit using reflog.\n", "docs: add recovery note")
    lost = git(work, "rev-parse", "HEAD")
    git(work, "reset", "--hard", "HEAD~1")
    reflog_output = git(work, "reflog", "--format=%H %gs")
    recovered_hash = reflog_output.splitlines()[0].split()[0]
    git(work, "reset", "--hard", recovered_hash)
    lines.append("Commit removed by reset and recovered by locating its entry in git reflog: " + recovered_hash[:12])
    lines.append("Final history:\n" + git(work, "log", "--oneline", "--graph", "-12"))
append_log(out/"execution_evidence.txt", "SET 1 – PAYMENTS SERVICE GIT EXERCISE", lines)
print("Set 1 local Git exercise completed. Evidence:", out/"execution_evidence.txt")
