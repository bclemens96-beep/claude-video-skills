#!/usr/bin/env python3
"""Check every skill folder: frontmatter, README, and no leaked secrets or personal paths.

Usage: python scripts/validate_skills.py   (exit code 1 on any problem)
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LEAKS = [
    (re.compile(r"[A-Za-z]:\\Users\\", re.I), "Windows user path"),
    (re.compile(r"/Users/[A-Za-z0-9._-]+/"), "macOS user path"),
    (re.compile(r"/home/[A-Za-z0-9._-]+/"), "Linux home path"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"), "API key (sk-...)"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"), "GitHub token"),
    (re.compile(r"(api[_-]?key|secret|token)\s*[=:]\s*['\"]?[A-Za-z0-9_\-]{20,}", re.I), "hard-coded secret"),
]
TEXT_SUFFIXES = {".md", ".py", ".js", ".ts", ".json", ".txt", ".sh", ".yml", ".yaml"}


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields


def check_skill(folder):
    problems = []
    skill = folder / "SKILL.md"
    if not skill.is_file():
        return [f"{folder.name}: missing SKILL.md"]
    fm = frontmatter(skill.read_text(encoding="utf-8"))
    if fm is None:
        problems.append(f"{folder.name}: SKILL.md must start with --- frontmatter ---")
    else:
        name, desc = fm.get("name", ""), fm.get("description", "")
        if name != folder.name:
            problems.append(f"{folder.name}: name '{name}' must match the folder name")
        if not NAME_RE.match(folder.name) or len(folder.name) > 64:
            problems.append(f"{folder.name}: folder name must be lowercase-with-hyphens, max 64 chars")
        if not desc:
            problems.append(f"{folder.name}: description is empty")
        elif len(desc) > 1024:
            problems.append(f"{folder.name}: description is {len(desc)} chars (max 1024)")
    if not (folder / "README.md").is_file():
        problems.append(f"{folder.name}: missing README.md")
    return problems


def check_leaks():
    problems = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix not in TEXT_SUFFIXES:
            continue
        if path.name == "validate_skills.py":
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            for rx, label in LEAKS:
                if rx.search(line):
                    problems.append(f"{path.relative_to(ROOT)}:{n}: looks like a {label}")
    return problems


def main():
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    problems = [p for s in skills for p in check_skill(s)] + check_leaks()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for s in skills:
        if f"(skills/{s.name})" not in readme:
            problems.append(f"README.md: add a row for skills/{s.name} to the skills table")
    for p in problems:
        print("✗", p)
    print(f"{len(skills)} skills checked, {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
