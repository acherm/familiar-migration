# Positioning the FAMILIAR Migration on the GAI4SPL Model

> Analysis of where the FAMILIAR coding agent experience falls on the
> GAI4SPL automation levels (Greiner et al., VaMoS 2024), with evidence
> from commits, transcripts, and limitations.

---

## The GAI4SPL Levels (summary)

| Level | Automation | Scale | Task Type | Quality |
|-------|-----------|-------|-----------|---------|
| L0 | none | — | — | — |
| L1 | low | small files | any (variability-agnostic) | low |
| L2 | medium | small projects | any (variability-aware) | low |
| L3 | medium | multiple small projects | any | high |
| L4 | full | potentially unlimited | any (productive) | expert |

## Dimension-by-dimension analysis

### Scale: Level 3

The FAMILIAR migration involved **3 interconnected repositories** with **different technology stacks**:

| Repo | Language | Framework | Size |
|------|----------|-----------|------|
| familiar-language | Java | Eclipse/OSGi/Tycho/Xtext | 1,069 Java files, 26 modules |
| FOReverSE-KSynthesis | Scala | Maven/sbt | Scala+Java hybrid |
| webfml | Java + TypeScript | Spring Boot + React | Full-stack web app |

Total: 65K lines inserted, 829K lines deleted, 4,369 files changed.

This clearly exceeds Level 2's "small projects" and matches Level 3's "multiple small projects." The agent operated across **language boundaries** (Java, Scala, TypeScript), **build system boundaries** (Tycho, Maven, Vite), and **project dependency boundaries** (webfml depends on FAMILIAR JAR, which depends on KSynthesis).

**Evidence:** The cross-project coordination moment (ForeverseSynthesis.md, line 2314) where the human provided context about removed packages in another repo, and the agent's understanding of the Maven dependency chain (webfml → FAMILIAR JAR → KSynthesis).

### Task Type: Level 3 (with variability-specific mastery)

The agent performed both **generic SE tasks** and **variability-specific tasks**:

**Generic SE tasks:**
- Build system migration (Tycho 0.23→4.0, Java 6→11)
- Systematic debloating with impact prediction (828K lines)
- Full-stack web framework replacement (5 frameworks)
- Thread-safety diagnosis and fix
- Cross-project dependency management

**Variability-specific tasks (going beyond Level 2):**
- FM analysis: dead features, false optionals, validity checking — correctly using `fmv.deads()`, `fmv.falseOptionalFeatures()`, `fmv.isValid()`
- SAT-based configuration: constraint propagation with `OpSelection.SELECT/DESELECT/UNSELECT`, `AutoConfMode.MIN/MAX/RANDOM`
- FM visualization: correct OR/XOR/MUTEX group semantics, cross-tree constraint display
- FM synthesis: KSynthesis integration with `InteractiveFMSynthesizer`, `SmithWatermanMetric`
- Variant derivation: template engine with `{{#if Feature}}/{{#unless}}/{{#else}}` syntax

Level 2 states: *"Basic SE tasks, even when involving variability... on a small scale."*
Level 3 states: *"GAI can support most SE and SPLE tasks."*

Our experience matches Level 3: the agent handled **evolution and migration tasks at significant scale** and **became an experienced user of an existing PLE tool** (FAMILIAR) — exactly what Level 3 describes as its defining characteristic.

**Key evidence:** The agent learned FAMILIAR's API through `javap` bytecode decompilation (Webfml.md, lines 4807-4821, 6608-6631). It correctly used 15+ API methods across 4 variable types without any documentation. This is precisely what Level 3 envisions: *"this level of task support might only be achieved if the GAI becomes an experienced user of existing PLE tools."*

### Automation: Between Level 2 and Level 3

Level 2: *"Most of the development is performed by humans who trigger and guide the tasks."*
Level 3: *"Humans still provide the basic triggers... but many standard (and advanced) development tasks can be performed by the GAI."*

Our quantitative evidence:
- **126 human prompts** for **1,765 agent tool calls** → 14 tool calls per prompt
- **228 transcript lines** per human prompt → high autonomy
- Prompt categories: 18% directives, 18% commit/push, 11% feature requests, 10% bug reports, 3% approvals
- **The human never wrote or dictated code**
- Median interval between prompts: ~8 minutes

The interaction pattern is **"strategic steering with tactical autonomy"** (Insight 12):
- Human provides goals: "migrate to Java 11", "debloat TVL", "add configuration"
- Agent makes all technical decisions: using `javap`, choosing `synchronized` blocks, designing the template engine
- Human acts as visual oracle for frontend bugs and provides cross-project context

This is closer to Level 3 than Level 2. Level 2 describes humans doing "the majority of development tasks," which does not match our experience — the agent did the majority. But Level 3's description ("basic surveillance level of review") is slightly too autonomous — our human provided substantive domain guidance (what to debloat, which variability features to add, bug reports with context).

**Evidence for not-quite-Level-3 autonomy:** The thread-safety diagnosis took 3 attempts (retry → retry → root cause). The FM tree visualization required 3 human correction rounds. The config formatting needed 6 rounds. These show the agent cannot fully self-correct without human feedback loops.

### Quality: Between Level 2 and Level 3

Level 2: "low quality"
Level 3: "high quality"

Our evidence is mixed:

**High quality indicators:**
- All variability analysis assertions verified correct against FAMILIAR CLI (false optionals, dead features, validity)
- Build migration: zero regressions after 828K-line debloating
- SAT-based configuration: correct propagation in all tested scenarios
- Debloating impact predictions matched actual test results
- 240 errors self-corrected during the migration

**Quality gaps (not reaching "high" uniformly):**
- FM tree visualization: 3 iterations needed (FeatureIDE API subtleties)
- Frontend bugs: 5 UI issues requiring human as visual oracle
- Test coverage: correct but shallow — no negative cases for variability concepts (e.g., never tested `FM(A: [B] [C]; B->C;)` where C is NOT false optional)
- Silent failure mode: BDD flakiness can cause `falseOptionalFeatures()` to return empty set without error
- Thread-safety: symptom-first diagnosis (retry before root cause)

**The critical quality nuance:** The agent demonstrates *definitional understanding* of variability concepts (correct examples and assertions) but not *operational fluency* (doesn't probe boundary cases, doesn't mine existing test suite for richer patterns). This is a quality gap that separates Level 3 from Level 4.

---

## Overall Positioning

```
Level 0  ·  Level 1  ·  Level 2  ·  [████████ OUR EXPERIENCE ████████]  ·  Level 3  ·  Level 4
                                     ↑                                   ↑
                                     Exceeds L2 on scale,                Falls short on
                                     task type, automation               quality consistency
                                                                         and domain depth
```

**We position this experience at Level 2–3, with strong evidence for Level 3 on scale, task type, and automation, but falling short on quality consistency and domain depth.**

More precisely:
- **Scale: Level 3** — 3 projects, multiple languages, 829K lines
- **Task type: Level 3** — both SE and variability-specific tasks, including becoming an "experienced user" of FAMILIAR's API
- **Automation: Level 2-3** — strategic steering, not full autonomy; human essential for visual verification and cross-project context
- **Quality: Level 2-3** — correct on all tested variability operations, but test coverage is shallow and some SE tasks needed multiple iterations

---

## What this means for the GAI4SPL roadmap

### 1. Level 3 is achievable NOW for migration/modernization tasks

Greiner et al. wrote in February 2024 that Level 3 *"is highly challenging"* and *"requires an improved scale that goes significantly beyond today's capabilities."* Our January 2026 experience suggests **Level 3 is achievable for migration and modernization tasks** — precisely the *"evolution and migration tasks at a significant scale"* that Level 3 describes.

The key enabler: **agent-based architecture** (plan → explore → execute → iterate on errors), which Level 3 specifically anticipated: *"agent-based approaches (multiple GAIs) are necessary."* Claude Code's architecture (parallel exploration agents, plan mode, tool-use loops) matches this prediction.

### 2. The "experienced user of existing PLE tools" prediction is confirmed

Level 3 states: *"this level of task support might only be achieved if the GAI becomes an experienced user of existing PLE tools."* This is precisely what we observed: the agent learned FAMILIAR's Java API through `javap` decompilation, correctly used 15+ methods, and integrated KSynthesis (Scala) — all without documentation. The agent effectively *became a user* of FAMILIAR, not just a code generator.

### 3. The gap between Level 3 and Level 4 is about domain fluency

Level 4 requires *"competence similar to SPLE experts."* Our evidence shows the agent has **definitional understanding** but not **expert-level operational fluency**:
- Correct false optional detection, but no boundary-case testing
- Correct group semantics, but needed 3 iterations on the FeatureIDE API
- Correct derivation concept, but designed from general template knowledge, not SPL-specific derivation approaches (e.g., no delta-oriented programming, no feature-oriented composition)

This suggests the Level 3→4 transition requires not just more scale, but **domain-specific training or fine-tuning** — or at minimum, a domain expert in the loop to probe edge cases.

### 4. The "multiple GAIs" prediction materializes as sub-agents

Level 3 mentions *"agent-based approaches (multiple GAIs) are necessary."* In our experience, Claude Code used **parallel exploration agents** (e.g., 3 agents simultaneously analyzing Java version constraints, dependency compatibility, and Java compatibility issues at the start of the migration). This is a concrete instantiation of the "multiple GAIs" pattern Greiner et al. envisioned.

### 5. The quality dimension needs refinement

The GAI4SPL model uses a single "quality" dimension (low/high/expert). Our experience suggests this should be decomposed:
- **Correctness**: high — all assertions verified correct
- **Completeness**: medium — shallow test coverage, no negative cases
- **Robustness**: medium — silent failures inherited from APIs, visual bugs undetected
- **Domain depth**: low-medium — definitional understanding without operational fluency

A refined quality model would better capture where agents currently stand.

---

## Evidence Table

| GAI4SPL Dimension | Level | Key Evidence |
|-------------------|-------|-------------|
| Scale | L3 | 3 repos, 3 languages, 829K lines, cross-project dependencies |
| Task type (SE) | L3 | Build migration, debloating, full-stack rewrite, thread-safety |
| Task type (variability) | L2-3 | Dead features, false optionals, SAT config, derivation — correct but not deep |
| Automation | L2-3 | 14 tool calls/prompt, human never writes code, but human essential for visual+domain |
| Quality (correctness) | L3 | All variability assertions verified against CLI |
| Quality (completeness) | L2 | No negative test cases, no boundary probing |
| Quality (robustness) | L2 | Silent BDD failures, 5 frontend bugs, 3 iterations on FM tree |
| Tool usage | L3 | Learned FAMILIAR API via javap — "became experienced user" |
| Agent architecture | L3 | Parallel sub-agents, plan mode, error-driven iteration |

---

## Suggested paper framing

> Our experience provides **the first empirical evidence for Level 3 of the GAI4SPL model** (Greiner et al., VaMoS 2024) in a migration/modernization context. The agent operated across three interconnected projects at significant scale, became an "experienced user" of an existing PLE tool (as Level 3 predicts), and performed both generic SE and variability-specific tasks with strategic human oversight. However, quality gaps — particularly the absence of boundary-case testing for variability concepts and the need for human visual verification — show that Level 3 is not uniformly achieved across all dimensions, and that the transition to Level 4 requires deeper domain fluency than current foundation models provide.
