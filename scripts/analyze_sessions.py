#!/usr/bin/env python3
"""
Analyze Claude Code session logs (history.txt files) from the FAMILIAR migration.
Extracts tool usage patterns, interaction dynamics, and key decision points.
"""

import re
import sys
import json
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime


SESSION_FILES = [
    Path.home() / "SANDBOX" / "familiar-language" / "history.txt",
    Path.home() / "SANDBOX" / "webfml" / "history.txt",
]


def parse_session(filepath):
    """Parse a Claude Code history.txt file into structured events."""
    if not filepath.exists():
        print(f"WARNING: {filepath} not found", file=sys.stderr)
        return []

    text = filepath.read_text(errors="replace")
    repo_name = filepath.parent.name
    events = []

    # Split into logical blocks (each starting with a tool call or agent message)
    lines = text.split("\n")

    current_event = None
    tool_pattern = re.compile(r"^⏺\s+(Bash|Read|Search|Write|Update|Web Search)\((.*?)(?:\)|$)")
    tool_pattern2 = re.compile(r"^⏺\s+(Bash|Read|Search|Write|Update|Web Search)\(")
    user_prompt = re.compile(r"^(?:❯|>)\s+(.+)")
    agent_message = re.compile(r"^⏺\s+(.+)")
    error_pattern = re.compile(r"Error|error|FAIL|fail|Exception")
    success_pattern = re.compile(r"success|SUCCESS|BUILD SUCCESS|Tests run:")

    tool_calls = Counter()
    user_prompts = []
    errors = []
    successes = []

    for i, line in enumerate(lines):
        line = line.strip()

        # User prompt
        m = user_prompt.match(line)
        if m:
            user_prompts.append({
                "line": i + 1,
                "text": m.group(1)[:200],
                "repo": repo_name,
            })
            continue

        # Tool calls
        m = tool_pattern2.match(line)
        if m:
            tool_name = m.group(1)
            tool_calls[tool_name] += 1

            # Check for specific patterns
            if "mvn" in line or "maven" in line.lower():
                tool_calls["maven_builds"] += 1
            if "git" in line:
                tool_calls["git_commands"] += 1
            if "npm" in line:
                tool_calls["npm_commands"] += 1
            continue

        # Error detection
        if error_pattern.search(line) and len(line) > 10:
            errors.append({
                "line": i + 1,
                "text": line[:200],
                "repo": repo_name,
            })

        # Success detection
        if success_pattern.search(line) and len(line) > 10:
            successes.append({
                "line": i + 1,
                "text": line[:200],
                "repo": repo_name,
            })

    return {
        "repo": repo_name,
        "filepath": str(filepath),
        "total_lines": len(lines),
        "tool_calls": dict(tool_calls),
        "user_prompts": user_prompts,
        "num_user_prompts": len(user_prompts),
        "num_errors_detected": len(errors),
        "num_successes_detected": len(successes),
        "errors_sample": errors[:20],
        "successes_sample": successes[:20],
    }


def analyze_interaction_patterns(sessions):
    """Analyze the interaction dynamics between human and agent."""
    print("\n" + "=" * 80)
    print("SESSION ANALYSIS")
    print("=" * 80)

    for session in sessions:
        print(f"\n--- {session['repo']} ---")
        print(f"  Session log: {session['total_lines']} lines")
        print(f"  User prompts: {session['num_user_prompts']}")
        print(f"  Errors encountered: {session['num_errors_detected']}")
        print(f"  Successes detected: {session['num_successes_detected']}")

        print(f"\n  Tool usage:")
        for tool, count in sorted(session["tool_calls"].items(), key=lambda x: -x[1]):
            print(f"    {tool}: {count}")

        print(f"\n  User prompts:")
        for p in session["user_prompts"]:
            print(f"    [{p['line']:4d}] {p['text'][:80]}")

    # Aggregate stats
    print("\n--- Aggregate Stats ---")
    total_lines = sum(s["total_lines"] for s in sessions)
    total_user_prompts = sum(s["num_user_prompts"] for s in sessions)
    all_tools = Counter()
    for s in sessions:
        all_tools.update(s["tool_calls"])

    print(f"  Total session log lines: {total_lines:,}")
    print(f"  Total user prompts: {total_user_prompts}")
    print(f"  Avg log lines per user prompt: {total_lines / max(total_user_prompts, 1):.0f}")
    print(f"\n  Combined tool usage:")
    for tool, count in sorted(all_tools.items(), key=lambda x: -x[1]):
        print(f"    {tool}: {count}")

    # Compute autonomy ratio (lines of agent work per user prompt)
    print(f"\n  Autonomy indicators:")
    print(f"    Agent lines per human prompt: {total_lines / max(total_user_prompts, 1):.1f}")
    print(f"    Human prompts total: {total_user_prompts}")
    print(f"    This suggests highly autonomous operation with minimal steering")

    return {
        "total_lines": total_lines,
        "total_user_prompts": total_user_prompts,
        "tool_usage": dict(all_tools),
    }


def extract_key_decisions(sessions):
    """Extract key decision points from the sessions."""
    print("\n--- Key Decision Points ---")
    print("(User prompts that likely triggered major agent actions)\n")

    for session in sessions:
        for p in session["user_prompts"]:
            text = p["text"].lower()
            # Flag interesting prompts
            interesting = False
            if any(w in text for w in ["migrate", "remove", "fix", "commit", "push",
                                        "test", "feature", "debloat", "clean",
                                        "modernize", "java", "spring", "react"]):
                interesting = True
            if interesting:
                print(f"  [{session['repo']:20s} L{p['line']:4d}] {p['text'][:100]}")


def export_latex_stats(sessions, aggregate, output_path):
    """Export session stats as LaTeX for the paper."""
    lines = []
    lines.append(r"\begin{table}[t]")
    lines.append(r"\centering")
    lines.append(r"\caption{Claude Code session statistics during the FAMILIAR migration.}")
    lines.append(r"\label{tab:sessions}")
    lines.append(r"\begin{tabular}{@{}lrr@{}}")
    lines.append(r"\toprule")
    lines.append(r"\textbf{Metric} & \textbf{familiar-language} & \textbf{webfml} \\")
    lines.append(r"\midrule")

    for metric_name, key in [
        ("Session log lines", "total_lines"),
        ("Human prompts", "num_user_prompts"),
        ("Errors encountered", "num_errors_detected"),
    ]:
        vals = [str(s.get(key, "N/A")) for s in sessions]
        lines.append(f"  {metric_name} & {' & '.join(vals)} \\\\")

    # Tool usage rows
    all_tools = set()
    for s in sessions:
        all_tools.update(s["tool_calls"].keys())

    for tool in sorted(all_tools):
        if tool in ("maven_builds", "git_commands", "npm_commands"):
            continue
        vals = [str(s["tool_calls"].get(tool, 0)) for s in sessions]
        lines.append(f"  Tool: {tool} & {' & '.join(vals)} \\\\")

    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")

    with open(output_path, "w") as f:
        f.write("\n".join(lines))
    print(f"\nLaTeX table exported to {output_path}")


if __name__ == "__main__":
    # Also accept additional session files as arguments
    session_files = list(SESSION_FILES)
    for arg in sys.argv[1:]:
        p = Path(arg)
        if p.exists():
            session_files.append(p)

    sessions = []
    for sf in session_files:
        if sf.exists():
            session = parse_session(sf)
            sessions.append(session)
            print(f"Parsed {sf}: {session['total_lines']} lines, {session['num_user_prompts']} user prompts")
        else:
            print(f"Skipping {sf} (not found)")

    aggregate = analyze_interaction_patterns(sessions)
    extract_key_decisions(sessions)

    output_dir = Path(__file__).parent.parent / "data"
    output_dir.mkdir(exist_ok=True)

    export_latex_stats(sessions, aggregate, output_dir / "sessions_table.tex")

    # Export raw data
    with open(output_dir / "sessions.json", "w") as f:
        json.dump({
            "sessions": [{k: v for k, v in s.items() if k != "errors_sample"} for s in sessions],
            "aggregate": aggregate,
        }, f, indent=2, default=str)
    print(f"JSON exported to {output_dir / 'sessions.json'}")
