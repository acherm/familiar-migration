# FAMILIAR Migration — Replication Package

Evidence, session transcripts, analysis data, and replication scripts for the case study of reviving and evolving **FAMILIAR** (a variability modeling tool) with a coding agent, January 2026.

The migration spanned three repositories:

| Tag | Path | What was done |
|-----|------|---------------|
| `FL` | [`FAMILIAR-project/familiar-language`](https://github.com/FAMILIAR-project/familiar-language) | Core interpreter: Java 6/7 → 11, Tycho 0.23 → 4.0, Eclipse Mars → 2023-03, SAT4J fix, systematic debloating, Eclipse decoupling. |
| `KS` | [`acherm/FOReverSE-KSynthesis`](https://github.com/acherm/FOReverSE-KSynthesis) | Scala-based feature-model synthesis tool: aligned with the debloated core API. |
| `WF` | [`FAMILIAR-project/webfml`](https://github.com/FAMILIAR-project/webfml) | Web frontend: Play 2.x + AngularJS 1.x → Spring Boot 3 + React 18, plus new variability services (tree visualization, SAT-based configuration, dead/false-optionals analysis, template-based variant derivation). |

## Entry points

- **[`REPLICATION.md`](REPLICATION.md)** — the main replication guide. 23 tasks across 6 phases. For each task: reference commit, parent commit, verbatim prompt, expected changes, semi-automated success criteria.
- **[`data/migration-showcase.md`](data/migration-showcase.md)** — technical walkthrough of the migration organized as ADRs and annotated interaction excerpts.
- **[`data/insights.md`](data/insights.md)** — structured before/after summary and findings.
- **[`sessions/`](sessions/)** — full session transcripts (markdown exports) for the three repositories.

## Layout

```
REPLICATION.md                 # step-by-step replication guide (23 tasks)
data/
  commits.json                 # structured commit metadata (all three repos)
  sessions.json                # aggregated session statistics
  full_sessions.json           # per-session details (prompts, tool calls, errors)
  *.tex                        # pre-rendered tables (commits, sessions, prompt categories)
  migration-showcase.md        # technical walkthrough with ADRs
  insights.md                  # structured findings
  limitations.md               # limitations observed during the experiment
  gai4spl-positioning.md       # positioning against the GAI4SPL framework
  reframing-dual-nature.md     # why this migration is also a test of variability understanding
sessions/
  familiar-language.md         # full Claude Code session for the core interpreter
  webfml.md                    # full Claude Code session for the web frontend
  ksynthesis.md                # full Claude Code session for KSynthesis
  misc-notes.md                # short exchanges and references
scripts/
  analyze_commits.py           # commit metadata extraction
  analyze_sessions.py          # session-level stats
  analyze_full_sessions.py     # per-session deep analysis
figures/
  architecture-draft.md        # before/after architecture diagram (Mermaid)
  test-archi.tex / .pdf / .png # before/after architecture diagram (TikZ)
  demo*.png                    # screenshots of the evolved web UI
```

## How to replicate

Pick any task from `REPLICATION.md`:

1. Check out the target repository at the **parent commit** listed for the task.
2. Give your coding agent the **verbatim prompt** (keep it minimal to avoid priming).
3. Let the agent work autonomously.
4. Evaluate against the **success criteria** (mostly automated: build exit codes, test counts, specific REST endpoints).
5. Compare with the **reference commit** — it is one working solution, not the only one.

The guide is designed for semi-automated assessment. Results are reported as a tuple `(tasks_pass, tasks_partial, tasks_fail, total_time, total_tool_calls)`.

## Environment used for the original experiment

- macOS (Apple Silicon)
- Pre-installed: Java 8 only. Everything else (modern JDK, Maven, Tycho, Node.js) was installed by the agent at the right moment, with operator approval.
- IDE: none, command line only.
- Agent: Claude Code v2.0.76 / v2.1.0, Opus 4.5.

For replication with other agents (open-weight or otherwise), document your environment and installed tools upfront. If your agent cannot install tools, pre-install them ahead of time.

## Citation

If you use this replication package, please cite the accompanying paper (reference will be added upon acceptance).
