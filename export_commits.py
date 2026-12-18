#!/usr/bin/env python3
"""扫描目录下的 git 仓库，按月统计提交，输出 data.json 给前端画年轮。

用法:
    python export_commits.py ~/code            # 扫描 ~/code 下的所有仓库
    python export_commits.py ~/code -o web/data.json
"""
import argparse, json, re, subprocess
from collections import defaultdict
from pathlib import Path

TYPES = ["feat", "fix", "docs", "refactor", "test", "chore"]
PREFIX = re.compile(r"^(\w+)(\(.+?\))?!?:")


def commit_type(subject: str) -> str:
    m = PREFIX.match(subject.strip().lower())
    return m.group(1) if m and m.group(1) in TYPES else "other"


def find_repos(root: Path, max_depth: int = 3):
    try:
        if (root / ".git").exists():
            yield root
            return
        if max_depth == 0:
            return
        children = sorted(root.iterdir())
    except (PermissionError, OSError):
        return  # 没权限的目录直接跳过
    for p in children:
        if p.is_dir() and not p.name.startswith("."):
            yield from find_repos(p, max_depth - 1)


def read_repo(repo: Path):
    out = subprocess.run(
        ["git", "-C", str(repo), "log", "--all", "--no-merges",
         "--pretty=format:%ad%x1f%s", "--date=short"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    months = defaultdict(lambda: defaultdict(int))
    for line in out.splitlines():
        if "\x1f" not in line:
            continue
        date, subject = line.split("\x1f", 1)
        months[date[:7]][commit_type(subject)] += 1
    rings = [
        {"month": m, "total": sum(t.values()), "types": dict(t)}
        for m, t in sorted(months.items())
    ]
    return {"name": repo.name, "rings": rings}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("-o", "--out", default="web/data.json")
    a = ap.parse_args()
    repos = [r for r in (read_repo(p) for p in find_repos(Path(a.root).expanduser())) if r["rings"]]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps({"types": TYPES + ["other"], "repos": repos},
                                      ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"导出 {len(repos)} 个仓库 -> {a.out}")


if __name__ == "__main__":
    main()
