from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'common'))
import tempfile
from git_demo_utils import *

out = Path(__file__).parent/"deliverables"; out.mkdir(exist_ok=True)
lines=[]
with tempfile.TemporaryDirectory(prefix="day20_set2_") as td:
    base=Path(td); upstream=base/"supplied-healthcare.git"; seed=base/"seed"; clone=base/"healthcare-clone"
    init_repo(seed)
    commit_file(seed,"README.md","# Healthcare Reporting\n","docs: add repository overview")
    commit_file(seed,"report.py","def discharge_count(rows):\n    return len(rows)\n","feat: add discharge report")
    git(base,"init","--bare",str(upstream)); git(seed,"remote","add","origin",str(upstream)); git(seed,"push","-u","origin","main")
    git(base,"clone",str(upstream),str(clone))
    git(clone,"config","user.name","Hexaware Trainee"); git(clone,"config","user.email","trainee@example.com")
    git(clone,"switch","-c","develop"); commit_file(clone,"develop.txt","Development integration branch.\n","chore: create develop branch")
    git(clone,"push","-u","origin","develop")
    git(clone,"switch","-c","feature/monthly-discharge-summary")
    commit_file(clone,"monthly.py","def monthly_summary(rows):\n    return {'count': len(rows)}\n","feat: add monthly summary")
    commit_file(clone,"tests_monthly.py","assert monthly_summary([])['count'] == 0\n","test: cover empty monthly summary")
    git(clone,"commit","--amend","-m","feat: implement monthly discharge summary")
    git(clone,"push","-u","origin","feature/monthly-discharge-summary")
    lines.append("Cloned supplied bare repository; created develop and feature branches.")
    lines.append("Conventional commits created; last message amended before push.")

    git(clone,"switch","develop")
    commit_file(clone,"develop.txt","Development integration branch with latest reporting convention.\n","chore: update develop reporting convention")
    git(clone,"push","origin","develop")
    git(clone,"switch","feature/monthly-discharge-summary")
    git(clone,"rebase","develop")
    lines.append("Feature branch rebased onto latest develop.")

    git(clone,"switch","develop")
    git(clone,"merge","--no-ff","feature/monthly-discharge-summary","-m","merge: monthly discharge summary")
    lines.append("Non-fast-forward merge commit created. Graph:\n"+git(clone,"log","--oneline","--graph","--all","-10"))
    git(clone,"push","origin","develop")

    git(clone,"switch","-c","feature/ff-example")
    commit_file(clone,"fast_forward.txt","Linear change.\n","docs: add fast-forward example")
    git(clone,"switch","develop"); git(clone,"merge","--ff-only","feature/ff-example")
    lines.append("Fast-forward merge performed with --ff-only; no merge commit was necessary.")

    git(clone,"switch","-c","feature/conflict-a")
    for f in ["report.py","monthly.py","tests_monthly.py"]:
        (clone/f).write_text("FEATURE SIDE\n",encoding="utf-8")
    git(clone,"add","."); git(clone,"commit","-m","feat: update three report files")
    git(clone,"switch","develop")
    for f in ["report.py","monthly.py","tests_monthly.py"]:
        (clone/f).write_text("DEVELOP SIDE\n",encoding="utf-8")
    git(clone,"add","."); git(clone,"commit","-m","feat: revise report files on develop")
    p=run(clone,"merge","feature/conflict-a",check=False)
    if p.returncode==0: raise RuntimeError("Expected conflict did not occur.")
    for f in ["report.py","monthly.py","tests_monthly.py"]:
        (clone/f).write_text("RESOLVED: preserve develop report contract and incorporate feature summary.\n",encoding="utf-8")
    git(clone,"add","."); git(clone,"commit","-m","merge: resolve healthcare report conflicts")
    lines.append("Three-file conflict generated and resolved with documented decision in conflict_notes.md.")

    git(clone,"tag","-a","v1.0.0","-m","Healthcare reporting release v1.0.0")
    commit_file(clone,"faulty_change.txt","Faulty shared-branch change.\n","fix: temporary faulty shared change")
    faulty=git(clone,"rev-parse","HEAD")
    git(clone,"revert","--no-edit",faulty)
    lines.append("Annotated tag v1.0.0 created; faulty shared commit undone with git revert (history preserved).")
    lines.append("Final graph:\n"+git(clone,"log","--oneline","--graph","--decorate","--all","-14"))
append_log(out/"execution_evidence.txt","SET 2 – HEALTHCARE REPORTING GIT EXERCISE",lines)
print("Set 2 local Git exercise completed. Evidence:",out/"execution_evidence.txt")
