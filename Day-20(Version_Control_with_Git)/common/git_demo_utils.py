from pathlib import Path
import subprocess, tempfile, os, shutil

def run(repo, *args, check=True):
    p = subprocess.run(["git", *args], cwd=repo, text=True, capture_output=True)
    if check and p.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed:\n{p.stdout}\n{p.stderr}")
    return p

def git(repo, *args):
    p = run(repo, *args)
    return p.stdout.strip()

def init_repo(path, branch="main"):
    path.mkdir(parents=True, exist_ok=True)
    git(path, "init", "-b", branch)
    git(path, "config", "user.name", "Hexaware Trainee")
    git(path, "config", "user.email", "trainee@example.com")

def commit_file(repo, name, content, message):
    (repo/name).write_text(content, encoding="utf-8")
    git(repo, "add", name)
    git(repo, "commit", "-m", message)

def append_log(path, title, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(title + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
