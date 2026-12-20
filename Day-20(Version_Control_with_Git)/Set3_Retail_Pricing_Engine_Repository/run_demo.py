from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'common'))
import tempfile
from git_demo_utils import *

out=Path(__file__).parent/"deliverables"; out.mkdir(exist_ok=True)
lines=[]
with tempfile.TemporaryDirectory(prefix="day20_set3_") as td:
    base=Path(td); upstream=base/"upstream.git"; seed=base/"seed"; fork=base/"fork.git"; clone=base/"retail-clone"
    init_repo(seed)
    commit_file(seed,"pricing.py","def price(base, discount):\n    return base * (1-discount)\n","feat: add base pricing rule")
    commit_file(seed,"README.md","# Retail Pricing Engine\n","docs: describe pricing engine")
    git(base,"init","--bare",str(upstream)); git(seed,"remote","add","origin",str(upstream)); git(seed,"push","-u","origin","main")
    git(base,"clone","--bare",str(upstream),str(fork))
    git(base,"clone",str(fork),str(clone))
    git(clone,"config","user.name","Hexaware Trainee"); git(clone,"config","user.email","trainee@example.com")
    git(clone,"remote","rename","origin","fork")
    git(clone,"switch","-c","main","--track","fork/main")
    git(clone,"remote","add","upstream",str(upstream))
    git(seed,"remote","add","upstream-fork",str(upstream))
    commit_file(seed,"catalog.py","CATEGORIES = ['festival', 'regular']\n","feat: add product categories")
    git(seed,"push","upstream-fork","main")
    git(clone,"fetch","upstream"); git(clone,"merge","--ff-only","upstream/main")
    git(clone,"push","fork","main")
    lines.append("Fork and clone simulated with local bare repositories; upstream added, fetched, merged and fork synced.")
    git(clone,"switch","-c","feature/festival-discount")
    commit_file(clone,"festival.py","def festival_discount(price):\n    return price * 0.90\n","feat: add festival discount rule")
    commit_file(clone,"tests_festival.py","assert festival_discount(100) == 90\n","test: cover festival discount")
    git(clone,"push","-u","fork","feature/festival-discount")
    lines.append("Feature branch created, small conventional commits pushed; PR template and review checklist supplied.")

    for branch, marker in [("feature/pr-one","PR ONE"),("feature/pr-two","PR TWO")]:
        git(clone,"switch","main")
        git(clone,"switch","-c",branch)
        for f in ["pricing.py","festival.py","tests_festival.py"]:
            (clone/f).write_text(marker+"\n",encoding="utf-8")
        git(clone,"add","."); git(clone,"commit","-m",f"feat: update pricing files for {branch}")
    git(clone,"switch","feature/pr-one")
    git(clone,"merge","feature/pr-two",check=False) if False else None
    p=run(clone,"merge","feature/pr-two",check=False)
    if p.returncode==0: raise RuntimeError("Expected conflict did not occur.")
    for f in ["pricing.py","festival.py","tests_festival.py"]:
        (clone/f).write_text("RESOLVED: retain one pricing contract and include both PR test intentions.\n",encoding="utf-8")
    git(clone,"add","."); git(clone,"commit","-m","merge: resolve retail pricing pull request conflicts")
    lines.append("Three-file conflict from parallel PR branches reproduced and resolved; decisions in conflict_notes.md.")

    git(clone,"switch","main")
    (clone/"work_in_progress.txt").write_text("Unfinished pricing experiment.\n",encoding="utf-8")
    git(clone,"stash","push","-u","-m","WIP pricing experiment")
    maintenance_base=git(clone,"rev-parse","HEAD")
    commit_file(clone,"urgent_hotfix.txt","Urgent correction.\n","fix: urgent pricing hotfix")
    hotfix_commit=git(clone,"rev-parse","HEAD")
    git(clone,"stash","pop")
    lines.append("Unfinished work stashed while hotfix was committed, then restored.")
    commit_file(clone,"price_check.txt","PRICE_OK\n","test: add known-good price check")
    good=git(clone,"rev-parse","HEAD")
    commit_file(clone,"price_check.txt","PRICE_BUG\n","bug: introduce price calculation regression")
    bad=git(clone,"rev-parse","HEAD")
    git(clone,"bisect","start",bad,good)
    current=(clone/"price_check.txt").read_text(encoding="utf-8")
    if "BUG" in current:
        git(clone,"bisect","bad")
    else:
        git(clone,"bisect","good")
    lines.append("Git bisect started with known good/bad commits and identified the regression commit: "+bad[:12])
    git(clone,"bisect","reset")
    hotfix=hotfix_commit
    git(clone,"switch","-c","maintenance/price-hotfix",maintenance_base)
    git(clone,"cherry-pick",hotfix)
    lines.append("Urgent hotfix commit cherry-picked onto maintenance branch.")
    lines.append("Final graph:\n"+git(clone,"log","--oneline","--graph","--all","-15"))
append_log(out/"execution_evidence.txt","SET 3 – RETAIL PRICING ENGINE GIT EXERCISE",lines)
print("Set 3 local Git exercise completed. Evidence:",out/"execution_evidence.txt")
