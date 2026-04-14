#!/usr/bin/env python3
"""
Analyze git commits across FAMILIAR migration repositories.
Extracts quantitative data for the VARIABILITY 2026 paper.
"""

import subprocess
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from collections import defaultdict

REPOS = {
    "familiar-language": {
        "path": Path.home() / "SANDBOX" / "familiar-language",
        "branch": "cc-opus-migration",
        "base": "origin/master",
    },
    "webfml": {
        "path": Path.home() / "SANDBOX" / "webfml",
        "branch": "master",
        "since": "2025-12-01",
    },
    "FOReverSE-KSynthesis": {
        "path": Path.home() / "SANDBOX" / "FOReverSE-KSynthesis",
        "branch": "master",
        "base": "origin/master",
    },
}


def run_git(repo_path, args):
    """Run a git command and return stdout."""
    result = subprocess.run(
        ["git", "-C", str(repo_path)] + args,
        capture_output=True, text=True
    )
    return result.stdout.strip()


def get_commits(repo_name, repo_info):
    """Get detailed commit info for migration commits."""
    path = repo_info["path"]

    if "base" in repo_info:
        log_range = f"{repo_info['base']}..{repo_info['branch']}"
    else:
        log_range = f"--since={repo_info['since']}"

    # Get commit log with stats
    log_format = "%H|%ai|%s"
    raw = run_git(path, ["log", "--format=" + log_format, log_range])

    if not raw:
        return []

    commits = []
    for line in raw.strip().split("\n"):
        parts = line.split("|", 2)
        if len(parts) != 3:
            continue
        sha, date_str, subject = parts

        # Get diffstat for this commit
        stat = run_git(path, ["diff", "--shortstat", f"{sha}~1..{sha}"])
        files_changed = insertions = deletions = 0
        if stat:
            m = re.search(r"(\d+) files? changed", stat)
            if m: files_changed = int(m.group(1))
            m = re.search(r"(\d+) insertions?", stat)
            if m: insertions = int(m.group(1))
            m = re.search(r"(\d+) deletions?", stat)
            if m: deletions = int(m.group(1))

        # Categorize commit
        category = categorize_commit(subject)

        commits.append({
            "repo": repo_name,
            "sha": sha[:8],
            "date": date_str,
            "subject": subject,
            "files_changed": files_changed,
            "insertions": insertions,
            "deletions": deletions,
            "category": category,
        })

    return commits


def categorize_commit(subject):
    """Categorize a commit by its nature."""
    subject_lower = subject.lower()

    if any(w in subject_lower for w in ["remove", "cleanup", "clean up", "delete"]):
        return "debloating"
    elif any(w in subject_lower for w in ["migrate", "modernize", "upgrade"]):
        return "migration"
    elif any(w in subject_lower for w in ["fix", "resolve", "improve"]):
        return "bugfix"
    elif any(w in subject_lower for w in ["feat:", "add"]):
        return "feature"
    elif any(w in subject_lower for w in ["test", "verify"]):
        return "testing"
    elif any(w in subject_lower for w in ["doc", "readme"]):
        return "documentation"
    elif any(w in subject_lower for w in ["chore", "merge"]):
        return "chore"
    else:
        return "other"


def analyze_file_types(repo_path, base, head):
    """Analyze what types of files were changed."""
    diff_files = run_git(repo_path, ["diff", "--name-only", f"{base}..{head}"])
    if not diff_files:
        return {}

    extensions = defaultdict(int)
    for f in diff_files.split("\n"):
        ext = Path(f).suffix.lower() or "(no ext)"
        extensions[ext] += 1

    return dict(sorted(extensions.items(), key=lambda x: -x[1]))


def print_summary(all_commits):
    """Print a summary of the migration."""
    print("=" * 80)
    print("FAMILIAR MIGRATION ANALYSIS")
    print("=" * 80)

    # Timeline
    dates = [c["date"][:10] for c in all_commits]
    print(f"\nTimeline: {min(dates)} to {max(dates)}")
    print(f"Total commits: {len(all_commits)}")

    # Per-repo stats
    print("\n--- Per-Repository Stats ---")
    for repo in REPOS:
        repo_commits = [c for c in all_commits if c["repo"] == repo]
        if not repo_commits:
            continue
        total_ins = sum(c["insertions"] for c in repo_commits)
        total_del = sum(c["deletions"] for c in repo_commits)
        total_files = sum(c["files_changed"] for c in repo_commits)
        print(f"\n{repo}:")
        print(f"  Commits: {len(repo_commits)}")
        print(f"  Files changed: {total_files}")
        print(f"  Insertions: {total_ins:,}")
        print(f"  Deletions: {total_del:,}")
        print(f"  Net: {total_ins - total_del:+,}")

    # Category breakdown
    print("\n--- Commit Categories ---")
    categories = defaultdict(int)
    for c in all_commits:
        categories[c["category"]] += 1
    for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {count}")

    # Per-day activity
    print("\n--- Daily Activity ---")
    daily = defaultdict(list)
    for c in all_commits:
        day = c["date"][:10]
        daily[day].append(c)
    for day in sorted(daily.keys()):
        commits = daily[day]
        ins = sum(c["insertions"] for c in commits)
        dels = sum(c["deletions"] for c in commits)
        print(f"  {day}: {len(commits)} commits, +{ins:,} -{dels:,}")

    # Totals
    print("\n--- Grand Totals ---")
    total_ins = sum(c["insertions"] for c in all_commits)
    total_del = sum(c["deletions"] for c in all_commits)
    total_files = sum(c["files_changed"] for c in all_commits)
    print(f"  Total commits: {len(all_commits)}")
    print(f"  Total files changed: {total_files:,}")
    print(f"  Total insertions: {total_ins:,}")
    print(f"  Total deletions: {total_del:,}")
    print(f"  Net change: {total_ins - total_del:+,}")

    # Detailed commit list
    print("\n--- All Commits (chronological) ---")
    for c in sorted(all_commits, key=lambda x: x["date"]):
        print(f"  [{c['repo'][:3]}] {c['date'][:16]} {c['sha']} [{c['category']:12s}] {c['subject'][:70]}")


def export_json(all_commits, output_path):
    """Export data as JSON for further analysis."""
    data = {
        "generated": datetime.now().isoformat(),
        "commits": all_commits,
        "summary": {
            "total_commits": len(all_commits),
            "total_insertions": sum(c["insertions"] for c in all_commits),
            "total_deletions": sum(c["deletions"] for c in all_commits),
            "repos": list(REPOS.keys()),
        }
    }
    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"\nJSON exported to {output_path}")


def export_latex_table(all_commits, output_path):
    """Export a LaTeX table for the paper."""
    lines = []
    lines.append(r"\begin{table}[t]")
    lines.append(r"\centering")
    lines.append(r"\caption{Detailed commit log of the FAMILIAR migration.}")
    lines.append(r"\label{tab:commits}")
    lines.append(r"\small")
    lines.append(r"\begin{tabular}{@{}llrrrl@{}}")
    lines.append(r"\toprule")
    lines.append(r"\textbf{Date} & \textbf{Repo} & \textbf{+Lines} & \textbf{-Lines} & \textbf{Files} & \textbf{Category} \\")
    lines.append(r"\midrule")

    for c in sorted(all_commits, key=lambda x: x["date"]):
        repo_short = c["repo"].replace("familiar-language", "fam-lang").replace("FOReverSE-KSynthesis", "KSynth")
        date_short = c["date"][5:10]  # MM-DD
        lines.append(
            f"  {date_short} & \\texttt{{{repo_short}}} & "
            f"{c['insertions']:,} & {c['deletions']:,} & {c['files_changed']} & "
            f"{c['category']} \\\\"
        )

    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")

    with open(output_path, "w") as f:
        f.write("\n".join(lines))
    print(f"LaTeX table exported to {output_path}")


if __name__ == "__main__":
    all_commits = []
    for repo_name, repo_info in REPOS.items():
        if not repo_info["path"].exists():
            print(f"WARNING: {repo_info['path']} not found, skipping", file=sys.stderr)
            continue
        commits = get_commits(repo_name, repo_info)
        all_commits.extend(commits)
        print(f"Processed {repo_name}: {len(commits)} commits")

    print_summary(all_commits)

    output_dir = Path(__file__).parent.parent / "data"
    output_dir.mkdir(exist_ok=True)
    export_json(all_commits, output_dir / "commits.json")
    export_latex_table(all_commits, output_dir / "commits_table.tex")
