#!/usr/bin/env python3
"""
Analyze full Claude Code session transcripts (exported via /export).
Extracts detailed interaction data for the VARIABILITY 2026 paper.

Sources:
1. Exported .md files from /export command (full transcripts)
2. ~/.claude/history.jsonl (user prompts with timestamps)
3. ~/.claude/stats-cache.json (daily activity and token usage)
"""

import re
import json
import sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime

EXPORT_DIR = Path.home() / "SANDBOX" / "familiar-resurection" / "migration FML"
HISTORY_FILE = Path.home() / ".claude" / "history.jsonl"
STATS_FILE = Path.home() / ".claude" / "stats-cache.json"
OUTPUT_DIR = Path.home() / "SANDBOX" / "familiar-resurection" / "data"


def categorize_prompt(text):
    """Categorize a user prompt by its intent."""
    t = text.lower().strip()

    # Filter out slash commands
    if t.startswith("/"):
        return "meta"

    # Short confirmations
    if t in ("yes", "yes proceed", "ok", "continue", "y", "yes!"):
        return "approval"

    # Shell commands typed by the user (! prefix or bare commands)
    if re.match(r"^(mvn |npm |cd |git |java |vite|tsc |open |ls )", t):
        return "shell_command"

    # Commit/push requests
    if any(w in t for w in ["commit", "push", "merge"]):
        return "commit_push"

    # Bug report / error pasting
    if any(w in t for w in ["error", "failed", "bug", "not working", "not appearing",
                             "doesn't work", "issue", "fix"]):
        return "bug_report"

    # Feature request / new functionality
    if any(w in t for w in ["add", "implement", "create", "i want", "i'd like",
                             "can you add", "would it be possible", "new"]):
        return "feature_request"

    # Debloating / removal
    if any(w in t for w in ["remove", "debloat", "clean", "what else can be"]):
        return "debloating"

    # Review / feedback
    if any(w in t for w in ["great", "nice", "fantastic", "wonderful", "impressive",
                             "works", "very good"]):
        return "feedback_positive"

    # Architecture / design questions
    if any(w in t for w in ["what about", "would it make sense", "suggest",
                             "how can", "what if"]):
        return "question"

    # Testing
    if any(w in t for w in ["test", "verify", "check"]):
        return "testing"

    # Pasted data (JSON, logs, etc.)
    if t.startswith("{") or t.startswith("[") or "client:" in t:
        return "pasted_data"

    return "directive"


def parse_exported_transcript(filepath):
    """Parse a full exported transcript (.md file from /export).

    Uses a state machine to correctly distinguish user prompts from tool output.
    Two prompt marker formats exist:
    - v2.0.76 exports: lines starting with "> " (at column 0, no indentation)
    - v2.1.0 exports: lines starting with "❯ " (at column 0)

    User prompts can span multiple lines (continuation lines have no prefix).
    Lines inside tool output (under ⎿) must NOT be matched even if they start with ">".
    """
    text = filepath.read_text(errors="replace")
    name = filepath.stem
    lines = text.split("\n")

    # State machine
    # States: "normal", "tool_output", "user_prompt"
    state = "normal"

    user_prompts = []
    agent_messages = []
    tool_calls = Counter()
    errors = []
    file_reads = []
    file_edits = []
    bash_commands = []
    explore_calls = 0
    plan_refs = 0
    web_searches = 0

    current_prompt = None  # accumulator for multi-line prompts

    # Regex patterns (compiled once)
    # User prompt: must be at column 0 (no leading whitespace), "> " or "❯ "
    user_prompt_re = re.compile(r"^(?:> |❯ )(.+)")
    # Tool call line from agent
    tool_call_re = re.compile(r"^⏺\s+(Bash|Read|Write|Update|Search|Explore|Web Search)\(")
    # Agent message (not a tool call)
    agent_msg_re = re.compile(r"^⏺\s+(.+)")
    # Tool output continuation
    tool_output_re = re.compile(r"^\s+⎿")
    # Indented line (part of tool output or agent formatting)
    indented_re = re.compile(r"^[ \t]+\S")
    # Compaction / separator markers
    separator_re = re.compile(r"^[═─✻╭╰]")
    # "Crunched" or "Baked" markers (between user prompts)
    crunched_re = re.compile(r"^✻\s+(Crunched|Baked)")

    def finalize_prompt():
        """Save the accumulated current_prompt."""
        nonlocal current_prompt
        if current_prompt:
            full_text = " ".join(current_prompt["lines"]).strip()
            if full_text and not full_text.startswith("⎿"):
                current_prompt["text"] = full_text
                current_prompt["category"] = categorize_prompt(full_text)
                del current_prompt["lines"]
                user_prompts.append(current_prompt)
            current_prompt = None

    for i, raw_line in enumerate(lines):
        # Use raw_line (preserving leading whitespace) for indentation checks
        # Use stripped for content matching
        stripped = raw_line.strip()

        # --- Detect state transitions ---

        # Tool output lines (indented with ⎿)
        if tool_output_re.match(raw_line):
            finalize_prompt()
            state = "tool_output"
            # Check for errors inside tool output
            if re.search(r"Error:|error:|FAIL|Exception|Exit code [1-9]", stripped):
                errors.append({"line": i + 1, "text": stripped[:200]})
            continue

        # Agent tool call
        tool_match = tool_call_re.match(stripped)
        if tool_match:
            finalize_prompt()
            state = "normal"
            tool_name = tool_match.group(1)
            tool_calls[tool_name] += 1

            if tool_name == "Bash":
                cmd_match = re.search(r"Bash\((.+?)(?:\)$|\s*$)", stripped)
                if cmd_match:
                    cmd = cmd_match.group(1)
                    bash_commands.append(cmd[:200])
                    if "mvn" in cmd or "maven" in cmd.lower():
                        tool_calls["maven_builds"] += 1
                    if "git " in cmd:
                        tool_calls["git_commands"] += 1
                    if "npm " in cmd:
                        tool_calls["npm_commands"] += 1
                    if "java " in cmd:
                        tool_calls["java_executions"] += 1
            elif tool_name == "Read":
                file_reads.append(stripped)
            elif tool_name in ("Write", "Update"):
                file_edits.append(stripped)
            elif tool_name == "Explore":
                explore_calls += 1
            elif tool_name == "Web Search":
                web_searches += 1
            continue

        # Agent message (⏺ but not a tool call)
        agent_match = agent_msg_re.match(stripped)
        if agent_match and not tool_match:
            finalize_prompt()
            state = "normal"
            agent_messages.append({"line": i + 1, "text": agent_match.group(1)[:200]})

            if "Plan file referenced" in stripped:
                plan_refs += 1
            if re.search(r"Entered plan mode", stripped):
                tool_calls["plan_mode"] += 1
            continue

        # Separators / crunched markers
        if separator_re.match(stripped) or crunched_re.match(stripped):
            finalize_prompt()
            state = "normal"
            continue

        # User prompt detection
        prompt_match = user_prompt_re.match(raw_line)
        if prompt_match and state != "tool_output":
            finalize_prompt()
            state = "user_prompt"
            current_prompt = {
                "line": i + 1,
                "lines": [prompt_match.group(1).strip()],
            }
            continue

        # Continuation of multi-line user prompt
        if state == "user_prompt" and current_prompt:
            if stripped == "":
                # Blank line ends the prompt
                finalize_prompt()
                state = "normal"
            elif not indented_re.match(raw_line) and not stripped.startswith("⏺"):
                # Non-indented, non-agent line continues the prompt
                current_prompt["lines"].append(stripped)
            else:
                finalize_prompt()
                state = "normal"
            continue

        # Inside tool output: indented lines or continuation
        if state == "tool_output":
            if stripped == "" or indented_re.match(raw_line):
                # Still in tool output
                if re.search(r"Error:|error:|FAIL|Exception|Exit code [1-9]", stripped):
                    errors.append({"line": i + 1, "text": stripped[:200]})
                continue
            else:
                state = "normal"
                # Fall through to normal processing

        # Error detection in normal lines
        if re.search(r"Error:|error:|FAIL|Exception|Exit code [1-9]", stripped) and len(stripped) > 10:
            errors.append({"line": i + 1, "text": stripped[:200]})

        # Timeout detection
        if "timeout:" in stripped.lower():
            tool_calls["timeouts_set"] += 1

    # Finalize any remaining prompt
    finalize_prompt()

    # Compute prompt category distribution
    category_counts = Counter(p["category"] for p in user_prompts)

    return {
        "name": name,
        "filepath": str(filepath),
        "total_lines": len(lines),
        "file_size_kb": filepath.stat().st_size / 1024,
        "user_prompts": user_prompts,
        "num_user_prompts": len(user_prompts),
        "num_agent_messages": len(agent_messages),
        "tool_calls": dict(tool_calls),
        "total_tool_calls": sum(v for k, v in tool_calls.items()
                                if k not in ("maven_builds", "git_commands", "npm_commands",
                                            "java_executions", "timeouts_set",
                                            "plan_mode")),
        "num_errors": len(errors),
        "num_file_reads": len(file_reads),
        "num_file_edits": len(file_edits),
        "num_bash_commands": len(bash_commands),
        "explore_calls": explore_calls,
        "plan_refs": plan_refs,
        "web_searches": web_searches,
        "prompt_categories": dict(category_counts),
        "errors_sample": errors[:30],
        "agent_messages_sample": agent_messages[:20],
    }


def load_history_prompts():
    """Load user prompts from history.jsonl, grouped by session."""
    if not HISTORY_FILE.exists():
        return {}

    sessions = defaultdict(list)
    for line in HISTORY_FILE.read_text().split("\n"):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
            project = entry.get("project", "")
            if any(p in project for p in ["familiar-language", "webfml", "FOReverSE"]):
                sid = entry["sessionId"]
                sessions[sid].append({
                    "text": entry["display"],
                    "timestamp": entry["timestamp"],
                    "project": project.split("/")[-1],
                })
        except json.JSONDecodeError:
            continue

    # Sort prompts within each session
    for sid in sessions:
        sessions[sid].sort(key=lambda x: x["timestamp"])

    return dict(sessions)


def load_stats_cache():
    """Load daily activity and token usage from stats-cache.json."""
    if not STATS_FILE.exists():
        return None

    with open(STATS_FILE) as f:
        return json.load(f)


def print_full_report(transcripts, history_sessions, stats):
    """Print comprehensive analysis report."""
    print("=" * 90)
    print("FAMILIAR MIGRATION - FULL SESSION ANALYSIS")
    print("=" * 90)

    # Per-transcript analysis
    for t in transcripts:
        print(f"\n{'─' * 90}")
        print(f"📄 {t['name']}")
        print(f"{'─' * 90}")
        print(f"  Size: {t['total_lines']:,} lines ({t['file_size_kb']:.0f} KB)")
        print(f"  User prompts: {t['num_user_prompts']}")
        print(f"  Agent messages: {t['num_agent_messages']}")
        print(f"  Total tool calls: {t['total_tool_calls']}")
        print(f"  Errors encountered: {t['num_errors']}")

        print(f"\n  Tool breakdown:")
        for tool, count in sorted(t["tool_calls"].items(), key=lambda x: -x[1]):
            print(f"    {tool:20s}: {count}")

        print(f"\n  Prompt categories:")
        for cat, count in sorted(t.get("prompt_categories", {}).items(), key=lambda x: -x[1]):
            print(f"    {cat:20s}: {count}")

        print(f"\n  User prompts ({t['num_user_prompts']}):")
        for p in t["user_prompts"]:
            text = p["text"][:90]
            cat = p.get("category", "?")
            print(f"    [{p['line']:5d}] ({cat:16s}) {text}")

        # Autonomy ratio
        if t["num_user_prompts"] > 0:
            # Exclude meta prompts (/export, /init) from autonomy calculation
            substantive = [p for p in t["user_prompts"]
                           if p.get("category") not in ("meta",)]
            n_sub = len(substantive) or 1
            ratio = t["total_lines"] / n_sub
            tool_ratio = t["total_tool_calls"] / n_sub
            print(f"\n  Autonomy metrics (excluding meta prompts):")
            print(f"    Substantive prompts: {len(substantive)}")
            print(f"    Lines per substantive prompt: {ratio:.0f}")
            print(f"    Tool calls per substantive prompt: {tool_ratio:.1f}")

    # History-based analysis
    if history_sessions:
        print(f"\n{'─' * 90}")
        print(f"📊 History.jsonl Analysis (with timestamps)")
        print(f"{'─' * 90}")
        for sid, prompts in history_sessions.items():
            project = prompts[0]["project"]
            first_ts = datetime.fromtimestamp(prompts[0]["timestamp"] / 1000)
            last_ts = datetime.fromtimestamp(prompts[-1]["timestamp"] / 1000)
            duration = last_ts - first_ts
            print(f"\n  Session {sid[:8]} ({project}):")
            print(f"    Duration: {first_ts.strftime('%Y-%m-%d %H:%M')} → {last_ts.strftime('%Y-%m-%d %H:%M')}")
            print(f"    Span: {duration}")
            print(f"    Prompts: {len(prompts)}")

            # Compute inter-prompt intervals
            intervals = []
            for i in range(1, len(prompts)):
                dt = (prompts[i]["timestamp"] - prompts[i - 1]["timestamp"]) / 1000 / 60  # minutes
                intervals.append(dt)
            if intervals:
                print(f"    Median interval between prompts: {sorted(intervals)[len(intervals)//2]:.1f} min")
                print(f"    Max interval: {max(intervals):.1f} min")

    # Stats cache analysis
    if stats:
        print(f"\n{'─' * 90}")
        print(f"📈 Daily Activity (from stats-cache.json)")
        print(f"{'─' * 90}")

        migration_days = []
        for day in stats.get("dailyActivity", []):
            d = day["date"]
            if "2026-01-06" <= d <= "2026-01-13":
                migration_days.append(day)
                print(f"  {d}: {day['messageCount']:,} messages, "
                      f"{day['sessionCount']} sessions, "
                      f"{day['toolCallCount']:,} tool calls")

        if migration_days:
            total_msgs = sum(d["messageCount"] for d in migration_days)
            total_tools = sum(d["toolCallCount"] for d in migration_days)
            total_sessions = sum(d["sessionCount"] for d in migration_days)
            print(f"\n  Migration totals:")
            print(f"    Messages: {total_msgs:,}")
            print(f"    Tool calls: {total_tools:,}")
            print(f"    Sessions: {total_sessions}")

        print(f"\n  Token usage during migration:")
        for day in stats.get("dailyModelTokens", []):
            d = day["date"]
            if "2026-01-06" <= d <= "2026-01-13":
                for model, tokens in day["tokensByModel"].items():
                    print(f"    {d}: {model} - {tokens:,} tokens")

        # Longest session
        ls = stats.get("longestSession", {})
        if ls:
            print(f"\n  Longest session ever:")
            print(f"    ID: {ls.get('sessionId', 'N/A')[:8]}")
            print(f"    Messages: {ls.get('messageCount', 'N/A'):,}")
            dur_hrs = ls.get("duration", 0) / 1000 / 3600
            print(f"    Duration: {dur_hrs:.1f} hours")

    # Cross-validation with history.jsonl
    if history_sessions:
        print(f"\n{'─' * 90}")
        print(f"🔍 Cross-validation: transcripts vs history.jsonl")
        print(f"{'─' * 90}")

        # Map sessions to transcripts
        session_map = {
            "beb76787": "FAMILIAR cc migration",
            "a4647bbd": "Webfml",
            "dab821b5": "ForeverseSynthesis",
        }
        for sid, prompts in history_sessions.items():
            sid_short = sid[:8]
            transcript_name = session_map.get(sid_short, "?")
            matching_t = next((t for t in transcripts if t["name"] == transcript_name), None)
            t_count = matching_t["num_user_prompts"] if matching_t else "N/A"
            h_count = len(prompts)
            match = "✓" if t_count == h_count else "≠"
            print(f"  {sid_short} ({transcript_name}): "
                  f"transcript={t_count}, history.jsonl={h_count} {match}")

            if matching_t and t_count != h_count:
                # Show prompts in history but not transcript (or vice versa)
                t_texts = {p["text"][:50] for p in matching_t["user_prompts"]}
                h_texts = {p["text"][:50] for p in prompts}
                only_history = h_texts - t_texts
                if only_history:
                    print(f"    Only in history.jsonl ({len(only_history)}):")
                    for t_text in sorted(only_history)[:5]:
                        print(f"      - {t_text}")

    # Aggregate summary
    print(f"\n{'=' * 90}")
    print(f"SUMMARY FOR PAPER")
    print(f"{'=' * 90}")
    total_prompts = sum(t["num_user_prompts"] for t in transcripts)
    total_tool_calls = sum(t["total_tool_calls"] for t in transcripts)
    total_lines = sum(t["total_lines"] for t in transcripts)
    total_errors = sum(t["num_errors"] for t in transcripts)

    print(f"  Transcript lines: {total_lines:,}")
    print(f"  Human prompts (from transcripts): {total_prompts}")
    if history_sessions:
        hist_prompts = sum(len(p) for p in history_sessions.values())
        print(f"  Human prompts (from history.jsonl): {hist_prompts}")
    print(f"  Agent tool calls (from transcripts): {total_tool_calls}")
    print(f"  Errors encountered: {total_errors}")
    if total_prompts > 0:
        print(f"  Avg tool calls per prompt: {total_tool_calls/total_prompts:.1f}")
        print(f"  Avg transcript lines per prompt: {total_lines/total_prompts:.0f}")

    # Combined prompt categories
    all_categories = Counter()
    for t in transcripts:
        all_categories.update(t.get("prompt_categories", {}))
    print(f"\n  Prompt categories (all transcripts):")
    for cat, count in sorted(all_categories.items(), key=lambda x: -x[1]):
        pct = 100 * count / max(total_prompts, 1)
        print(f"    {cat:20s}: {count:3d} ({pct:.0f}%)")

    # Combined tool usage
    all_tools = Counter()
    for t in transcripts:
        all_tools.update(t["tool_calls"])
    print(f"\n  Combined tool usage across all transcripts:")
    for tool, count in sorted(all_tools.items(), key=lambda x: -x[1]):
        print(f"    {tool:20s}: {count}")


def export_for_paper(transcripts, history_sessions, stats):
    """Export structured data for the paper."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Full analysis JSON
    data = {
        "generated": datetime.now().isoformat(),
        "transcripts": [{k: v for k, v in t.items()
                         if k not in ("errors_sample", "agent_messages_sample")}
                        for t in transcripts],
        "history_sessions": {sid: prompts for sid, prompts in (history_sessions or {}).items()},
    }

    # Add stats
    if stats:
        migration_activity = [d for d in stats.get("dailyActivity", [])
                              if "2026-01-06" <= d["date"] <= "2026-01-13"]
        migration_tokens = [d for d in stats.get("dailyModelTokens", [])
                            if "2026-01-06" <= d["date"] <= "2026-01-13"]
        data["migration_activity"] = migration_activity
        data["migration_tokens"] = migration_tokens
        data["longest_session"] = stats.get("longestSession", {})

    with open(OUTPUT_DIR / "full_sessions.json", "w") as f:
        json.dump(data, f, indent=2, default=str)

    # Match transcripts to columns
    cols = {}
    for t in transcripts:
        if "FAMILIAR" in t["name"]:
            cols["fam"] = t
        elif "Forev" in t["name"]:
            cols["ks"] = t
        elif "ebfml" in t["name"] or "Webfml" in t["name"]:
            cols["web"] = t

    # LaTeX table 1: Session overview
    lines = []
    lines.append(r"\begin{table}[t]")
    lines.append(r"\centering")
    lines.append(r"\caption{Session statistics for the FAMILIAR migration.}")
    lines.append(r"\label{tab:sessions}")
    lines.append(r"\begin{tabular}{@{}lrrrr@{}}")
    lines.append(r"\toprule")
    lines.append(r" & \textbf{familiar-lang.} & \textbf{KSynthesis} & \textbf{webfml} & \textbf{Total} \\")
    lines.append(r"\midrule")

    for label, key in [
        ("Transcript lines", "total_lines"),
        ("Human prompts", "num_user_prompts"),
        ("Agent tool calls", "total_tool_calls"),
        ("Agent messages", "num_agent_messages"),
        ("Errors encountered", "num_errors"),
    ]:
        vals = []
        total = 0
        for col_key in ["fam", "ks", "web"]:
            v = cols.get(col_key, {}).get(key, 0)
            vals.append(f"{v:,}")
            total += v
        lines.append(f"  {label} & {' & '.join(vals)} & {total:,} \\\\")

    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")

    with open(OUTPUT_DIR / "full_sessions_table.tex", "w") as f:
        f.write("\n".join(lines))

    # LaTeX table 2: Prompt categories
    all_cats = Counter()
    for t in transcripts:
        all_cats.update(t.get("prompt_categories", {}))
    cat_lines = []
    cat_lines.append(r"\begin{table}[t]")
    cat_lines.append(r"\centering")
    cat_lines.append(r"\caption{Categorization of human prompts during the migration.}")
    cat_lines.append(r"\label{tab:prompt-categories}")
    cat_lines.append(r"\begin{tabular}{@{}lrrrr@{}}")
    cat_lines.append(r"\toprule")
    cat_lines.append(r"\textbf{Category} & \textbf{familiar-lang.} & \textbf{KSynthesis} & \textbf{webfml} & \textbf{Total} \\")
    cat_lines.append(r"\midrule")

    all_cat_names = sorted(all_cats.keys(), key=lambda c: -all_cats[c])
    for cat in all_cat_names:
        vals = []
        for col_key in ["fam", "ks", "web"]:
            v = cols.get(col_key, {}).get("prompt_categories", {}).get(cat, 0)
            vals.append(str(v))
        total = all_cats[cat]
        cat_display = cat.replace("_", " ").title()
        cat_lines.append(f"  {cat_display} & {' & '.join(vals)} & {total} \\\\")

    cat_lines.append(r"\midrule")
    totals = []
    grand_total = 0
    for col_key in ["fam", "ks", "web"]:
        v = cols.get(col_key, {}).get("num_user_prompts", 0)
        totals.append(str(v))
        grand_total += v
    cat_lines.append(f"  \\textbf{{Total}} & {' & '.join(totals)} & {grand_total} \\\\")

    cat_lines.append(r"\bottomrule")
    cat_lines.append(r"\end{tabular}")
    cat_lines.append(r"\end{table}")

    with open(OUTPUT_DIR / "prompt_categories_table.tex", "w") as f:
        f.write("\n".join(cat_lines))

    print(f"\nExported to {OUTPUT_DIR / 'full_sessions.json'}")
    print(f"Exported to {OUTPUT_DIR / 'full_sessions_table.tex'}")


if __name__ == "__main__":
    # Parse exported transcripts
    transcripts = []
    if EXPORT_DIR.exists():
        for f in sorted(EXPORT_DIR.glob("*.md")):
            if f.stat().st_size > 1000:  # Skip tiny files
                t = parse_exported_transcript(f)
                transcripts.append(t)
                print(f"Parsed {f.name}: {t['total_lines']:,} lines, "
                      f"{t['num_user_prompts']} prompts, "
                      f"{t['total_tool_calls']} tool calls")

    # Load history.jsonl
    history_sessions = load_history_prompts()

    # Load stats cache
    stats = load_stats_cache()

    # Print report
    print_full_report(transcripts, history_sessions, stats)

    # Export for paper
    export_for_paper(transcripts, history_sessions, stats)
