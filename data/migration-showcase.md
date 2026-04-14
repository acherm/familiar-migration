# FAMILIAR Migration: Technical Showcase

> A detailed walkthrough of the migration of FAMILIAR across 3 projects by Claude Code (Opus 4.5), January 6–10, 2026.
> This document is organized as a series of Architecture Decision Records (ADRs), compact PR descriptions, and annotated interaction excerpts.
> Each entry demonstrates a specific capability and explains *why* it is noteworthy.

---

## Table of Contents

1. [The Starting Point](#1-the-starting-point)
2. [Phase 1: Core Migration — Java 11](#2-phase-1-core-migration)
3. [Phase 1b: The SAT4J Detective Story](#3-phase-1b-the-sat4j-detective-story)
4. [Phase 2: Systematic Debloating](#4-phase-2-systematic-debloating)
5. [Phase 3: Eclipse Decoupling](#5-phase-3-eclipse-decoupling)
6. [Phase 4: Cross-Project Alignment (KSynthesis)](#6-phase-4-cross-project-alignment)
7. [Phase 5: Web Modernization](#7-phase-5-web-modernization)
8. [Phase 6a: Feature Model Visualization](#8-phase-6a-feature-model-visualization)
9. [Phase 6b: SAT-Based Configuration](#9-phase-6b-sat-based-configuration)
10. [Phase 6c: Dead Features & False Optionals](#10-phase-6c-dead-features--false-optionals)
11. [Phase 6d: Variant Derivation](#11-phase-6d-variant-derivation)
12. [The Numbers](#12-the-numbers)

---

## 1. The Starting Point

**What we had (October 2021 — last commit):**

```
familiar-language/
├── 26 modules (!)
├── 1,069 Java files
├── 29 bundled JARs (some from 2008)
├── 113 test files (none runnable)
├── Build: Tycho 0.23.1 / Eclipse Mars / Java 6
└── Status: DOES NOT COMPILE on any JDK released after 2017
```

Key dependencies that would later be removed:
| Module | Purpose | State |
|--------|---------|-------|
| TVLPackagedAsMock | TVL language integration | Mock; never actually worked |
| S2T2toFML | Lero SPL tool bridge | Abandoned project |
| PacogenPlugin | Pairwise testing | Unused |
| FML3rdPartiesMisc | GUI (Prefuse visualization) | Deprecated |
| org.xtext.example.fmlero.* | Feature model DSL variant | Orphaned |

**The first prompt (Jan 6, 17:38):**

```
> I'd like to make it run with modern Java
```

The agent's response:

> *"This is a significant undertaking that requires careful planning."*
>
> → Launches 3 parallel exploration agents:
> - *"Find Java version constraints"* (30 tool uses, 40.9k tokens)
> - *"Analyze dependency compatibility"* (35 tool uses, 47.2k tokens)
> - *"Find Java compatibility issues"* (30 tool uses, 53.4k tokens)
>
> → Then asks:
> - *"Which Java version?"* → Java 11
> - *"What is your priority?"* → Minimal changes

**Why this matters:** From a single sentence, the agent scoped a multi-day migration project. It explored ~95 tool calls just to understand the situation before proposing a plan.

---

## 2. Phase 1: Core Migration

### ADR-01: Java 11 Migration Strategy

**Status:** Accepted
**Context:** FAMILIAR uses Tycho 0.23.1 (2015), targeting Eclipse Mars, Java 6/7. No modern JDK can build it.
**Decision:** Upgrade to Tycho 4.0.4, Xtext 2.30.0, Eclipse 2023-03 target platform. Keep changes minimal.
**Commit:** `e397412` — 55 files changed, +186 −300

**Key code changes (pom.xml):**
```xml
<!-- Before -->
<tycho.version>0.23.1</tycho.version>
<mars-repo.url>http://download.eclipse.org/releases/mars/</mars-repo.url>

<!-- After -->
<tycho.version>4.0.4</tycho.version>
<eclipse-repo.url>https://download.eclipse.org/releases/2023-03/</eclipse-repo.url>
```

**Every MANIFEST.MF:** `JavaSE-1.6` → `JavaSE-11` (across all modules)

### ADR-02: MWE2 Code Generation Bypass — The Pragmatic Pivot

**Status:** Accepted
**Context:** Xtext's MWE2 code generator fails on Java 11+ due to module system restrictions. The generated parser/lexer code is stable and already committed to git.

**The aha moment — from the transcript (line 1573-1638):**

```
Agent: "This is a known Java 9+ module system issue with MWE2."

→ First attempt: adds --add-opens flags to exec-maven-plugin
→ Build still fails

Agent: "Let me check if we can restore the generated code from git history"
→ git show HEAD:...src-gen/...FmlParser.java  // ← it exists!

Agent: "The generated code exists in git. Let me restore it instead of regenerating."
→ git checkout HEAD -- org.xtext.example.fml.parent/.../src-gen/
→ Changes <phase>generate-sources</phase> to <phase>none</phase>
```

```xml
<!-- The fix: disable generation, use pre-existing sources -->
<execution>
  <id>mwe2Launcher</id>
- <phase>generate-sources</phase>
+ <!-- Skip MWE2 on Java 11+ - use pre-generated sources from git -->
+ <phase>none</phase>
```

**Why this is impressive:** The agent tried the "correct" fix first (--add-opens), recognized it wasn't viable, then pivoted to a practical workaround that relies on understanding the Xtext build lifecycle: generated code is deterministic and version-stable, so skipping generation is safe. This is the kind of pragmatic judgment call a senior developer would make.

### The Payoff (line 2252):

```
> try running it

Agent: $ echo 'fm1 = FM(A: B C;)
print fm1' > /tmp/test.fml && java --add-opens java.base/java.lang.reflect=ALL-UNNAMED \
  -jar familiar.standalone/target/FAMILIAR-Standalone-1.0.10-jar-with-dependencies.jar \
  /tmp/test.fml

Output: A: C B ;
```

**FAMILIAR runs on Java 11.** First time in ~8 years that this tool compiles and runs.

---

## 3. Phase 1b: The SAT4J Detective Story

### ADR-03: SAT4J Version Conflict Resolution

**Status:** Accepted
**Commit:** `520a527` — 6 files, +12 −7. Test errors: 151 → 98
**Symptom:** `IncompatibleClassChangeError` when running tests

**The investigation (transcript lines 2761-3055) — four layers of diagnosis:**

**Layer 1: Discovery** — find all SAT4J JARs on the system
```
Agent: $ find . -name "org.sat4j*.jar" -path "*/lib/*"
→ FAMILIAR/lib/org.sat4j.core.jar
→ SPLAR-plugin/resources/lib/org.sat4j.core.jar
```

**Layer 2: Version extraction** — inspect each JAR's manifest
```
Agent: $ unzip -p FAMILIAR/lib/org.sat4j.core.jar META-INF/MANIFEST.MF | grep Version
→ Bundle-Version: 2.0.0.v20080320

Agent: $ unzip -p ~/.m2/.../de.ovgu.featureide.fm.core-2.7.5.jar META-INF/MANIFEST.MF
→ SAT4J 2.3.5

→ Eclipse 2023-03 provides SAT4J 2.3.6
```

**Layer 3: API incompatibility** — understand *why* versions conflict
```
Agent: "SAT4J 2.0.0: DimacsOutputSolver implemented ISolver directly.
        SAT4J 2.3.x: DimacsOutputSolver is now a decorator and doesn't implement ISolver."
```

**Layer 4: OSGi split-package conflict** — the deeper issue
```
Agent: "The issue is an OSGi split-package conflict.
        FAMILIAR imports SAT4J from Eclipse (2.3.6) but FeatureIDE bundles SAT4J 2.3.5."
```

**The fix:**
```diff
# FAMILIAR/META-INF/MANIFEST.MF
Bundle-ClassPath: .,
  lib/jgraph-5.5.1.jar,
- lib/org.sat4j.core.jar,     ← Remove 2008-era bundled JAR
  lib/pacogenIntern.jar,

Require-Bundle: ...
- org.sat4j.core,              ← Don't pull from Eclipse either
Import-Package: ...
+ org.sat4j.minisat,           ← Get everything from FeatureIDE's consistent 2.3.5
+ org.sat4j.tools,
```

**And physically delete the old JAR:**
```
$ rm FAMILIAR/lib/org.sat4j.core.jar  # 154KB, from 2008
```

**Why this is remarkable:** This diagnosis combines knowledge of:
- Maven dependency resolution
- OSGi classloading (Import-Package vs. Require-Bundle vs. Bundle-ClassPath)
- SAT4J's API evolution (2.0 → 2.3)
- Eclipse p2 repository mechanics
- FeatureIDE's internal packaging decisions

A human developer familiar with OSGi would recognize this pattern, but the progressive layer-by-layer narrowing from symptom to root cause — using `unzip -p` to extract manifests from JARs! — demonstrates systematic software archaeology.

---

## 4. Phase 2: Systematic Debloating

### ADR-04: TVL Removal — The Model Debloating

**Commit:** `e585f40` — 33 files, +6 −2,245

**Human prompt (line 3332):**
```
> I don't want to depend upon TVL, means you have to debloat code related to TVL
> (including test cases/suites) as well as dependencies...
> a key to success is to have the same results for test suite (same pass/failures),
> except for the TVL part that will no longer results.
> Explain what you will delete and your strategy
```

**Agent's structured impact analysis (lines 3385-3429):**

```
TVL Debloating Strategy

What Will Be Deleted:
1. Entire Module: TVLPackagedAsMock/
2. Test Package: familiar.test/.../tvl/ (6 files, 69 failing tests)
3. Source Files to Modify:
   - FMLtoTVLConverter.java — DELETE entirely
   - ExportTVLAction.java — DELETE entirely
   - ConvertAnalyzer.java — Remove TVL conversion case
   - FMBuilder.java — Remove TVL parsing
   ...

Expected Test Results After Debloating:
| Metric    | Before | After (Expected)    |
|-----------|--------|---------------------|
| Tests run | 958    | 889 (-69 TVL tests) |
| Errors    | 98     | 29 (-69 TVL errors) |
| Failures  | 33     | 33 (unchanged)      |
```

**The human's response:** `> yes proceed`

**Result: prediction matched reality.** The agent predicted the exact test count changes before making any modifications.

### ADR-05: Proactive Debloating Scan

**Human prompt (line 5462):** `> what else can be debloated?`

The agent's autonomous investigation:

```
Agent: $ grep -r "import.*gagawa" --include="*.java" . → 0 files
Agent: $ grep -r "import.*semanticvectors" --include="*.java" . → 0 files
Agent: $ grep -r "import.*concurrentlinkedhashmap" --include="*.java" . → 0 files

→ "Debloating candidates:
   gagawa-1.0.1.jar (115KB): No imports found — HTML generator, unused ← SAFE
   semanticvectors-3.8.jar (239KB): No imports found — search lib ← SAFE
   concurrentlinkedhashmap (54KB): No imports found ← SAFE
   choco-2.1.0-basic+old.jar (2.5MB): No imports found — solver ← SAFE but verify"
```

**The debloating sequence (8 commits, dependency order):**

```
Step 1: TVL             →  33 files,   -2,245 lines  (errors 98→28)
Step 2: fmlero + S2T2   → 191 files, -123,150 lines
Step 3: Pacogen          →  28 files,   -2,999 lines
Step 4: GUI + Prefuse    → 1099 files, -113,862 lines
Step 5: Unused JARs      →   6 files,       -9 lines
Step 6: Orphan projects  → 102 files,  -62,275 lines
Step 7: Folder cleanup   → 2383 files, -518,883 lines
Step 8: Eclipse UI       →  64 files,   -5,140 lines
─────────────────────────────────────────────────────
TOTAL:                    3906 files, -828,563 lines
Modules: 26 → 12 | JARs: 29 → 16 | Test regressions: 0
```

**Why this matters:** The agent performed dependency-aware dead code elimination at module granularity, using import graph analysis as a reachability proxy. Each removal was verified against the test suite. The *predictive* aspect (forecasting test count changes) shows it models the impact of changes before executing them.

---

## 5. Phase 3: Eclipse Decoupling

### ADR-06: Remove Eclipse UI Dependencies

**Commit:** `27e5c24` — 64 files, +121 −5,140

The agent removed:
- SWT wizard classes (`FirstPageWizard.java`, `MyWizard.java`, `SampleNewWizard.java`)
- Eclipse UI actions (`ExportAction.java`, `ImportAction.java`, menu contributions)
- `org.eclipse.ui` bundle dependency from MANIFEST.MF

**Result:** FAMILIAR becomes truly standalone — no Eclipse workbench needed. Can run as a JAR or embedded in a web server.

### ADR-07: Fix mvn clean install — Xtend-Gen Preservation

**Commit:** `c9eca5d` — 3 files, +5 −63

**The problem (discovered during testing):**
```
$ mvn clean install   → FAILS!
   [ERROR] FmlScopeProvider cannot be resolved to a type
```

**Agent's diagnosis (line 2920-2928):**
```
Agent: "The mvn clean removed the xtend-gen files. Let me restore them from git."
→ git checkout -- .../xtend-gen/
→ Changes pom.xml to skip Xtend compilation (same pattern as MWE2)
```

**Why notable:** The agent recognized this was the same class of problem as MWE2 (code generators that don't work on Java 11+) and applied the same workaround pattern. Pattern reuse across different tools in the same build ecosystem.

---

## 6. Phase 4: Cross-Project Alignment

### ADR-08: KSynthesis Scala Project Update

**Repo:** FOReverSE-KSynthesis (Scala)
**Commit:** `9693bc9` — 8 files, +172 −186

**The cross-project moment (ForeverseSynthesis.md, line 2297-2314):**

```
Agent: "The missing packages (fr.familiar.gui, fr.familiar.fm.converter.tvl)
        don't exist in any of your FAMILIAR jars. These appear to be GUI-related
        classes that may have been part of an Eclipse plugin version."
**Human provides the missing context:**
```
> ok, in fact fr.familiar.gui, fr.familiar.fm.converter.tvl have been removed
> recently in the FAMILIAR project... and so the jars.
> Please update the code accordingly
```

The agent then identified and fixed all Scala files referencing the removed packages — removing GUI imports from `FMSynthesisEnvironment.java`, `ClusterViewer.java`, `CliqueViewer.java`, etc.

**Why notable:** This is the only moment where the human needed to provide *cross-project context* — "I removed these packages in another repo." The agent couldn't know this because it was operating in a separate session. Once told, it fixed the Scala code autonomously.

---

## 7. Phase 5: Web Modernization

### ADR-09: Full-Stack Technology Replacement

**Commits:** `1efcaec` through `617e0ff` (8 commits, +7,462 lines)

**Technology replacement:**
| Layer | Before | After |
|-------|--------|-------|
| Backend framework | Play Framework 2.x | Spring Boot 3.x |
| Backend language | Scala | Java 21 |
| Frontend framework | AngularJS 1.x | React 18 |
| Frontend language | JavaScript | TypeScript |
| Build tool | sbt | Maven (backend) + Vite (frontend) |
| Template engine | Scala templates | JSX/TSX |

**The interaction (Webfml.md, line 224):**

```
> I've done the job for FAMILIAR-project and FOReverSE-KSynthesis...

Agent: "Let me build and run the backend now."
→ mvn spring-boot:run
→ npm run dev
→ "Frontend is running at http://localhost:5173"
→ "Backend needs FAMILIAR-Standalone and KSynthesis JARs..."
```

**Key architectural decision — wrapping FAMILIAR as a service:**

```java
// FamiliarInterpreterService.java — the core bridge
@Service
public class FamiliarInterpreterService {
    private final Map<String, FMLBasicInterpreter> interpreters = new ConcurrentHashMap<>();

    public Variable interpret(String sessionId, String command) {
        FMLBasicInterpreter interpreter = getInterpreter(sessionId);
        synchronized (interpreter) {   // ← Added later (Insight 5)
            interpreter.reset();
            return interpreter.eval(command);
        }
    }
}
```

**Why impressive:** The agent created a proper web service architecture around a CLI-era tool: per-session interpreter state via HTTP sessions, REST APIs with proper error handling, and (eventually) thread-safety. It understood that a CLI interpreter can't just be called directly from a multi-threaded web server.

---

## 8. Phase 6a: Feature Model Visualization

### PR: Add Feature Model Tree Visualization
**Commits:** `693cbc1` (+991 lines), `b6407b2` (+103 lines)

**Human prompt (Webfml.md, line 2133):**
```
> I now want to implement the display functionality... the idea is to display
> a feature model (a tree-like hierarchy) when clicking on "display"
```

**What the agent produced — correct group semantics:**

The agent traversed the FeatureIDE internal graph structure and correctly mapped edge types:

```java
// FamiliarInterpreterService.java — building the tree
FeatureGraph<String> diagram = fmv.getFm().getDiagram();
for (FeatureEdge edge : diagram.edges()) {
    switch (edge.getType()) {
        case FeatureEdge.HIERARCHY:  // parent-child
            if (isMandatory(parent, child, diagram))
                childNode.put("mandatory", true);
            break;
        case FeatureEdge.OR:         // at least one
            orGroups.add(groupChildren);
            break;
        case FeatureEdge.MUTEX:      // exactly one (XOR)
            xorGroups.add(groupChildren);
            break;
    }
}
```

**Cross-tree constraints — via javap:**
```
Agent: $ javap -classpath FAMILIAR-Standalone-*.jar \
         fr.familiar.variable.FeatureModelVariable | grep Constraint
→ public java.util.Set<gsd.synthesis.Expression<java.lang.String>> getAllConstraints();
```

Then rendered as:
```java
Set<Expression<String>> constraints = fmv.getAllConstraints();
// Renders as: "A ⟹ B" or "A ⟹ ¬B"
```

**Why notable:** The OR vs. XOR distinction is a classic source of confusion even for SPL students. The agent correctly distinguished `FeatureEdge.OR` ("at least one must be selected") from `FeatureEdge.MUTEX` ("exactly one") — a semantic distinction, not just a syntactic one. It discovered the `getAllConstraints()` method via `javap` bytecode decompilation because no documentation existed.

---

## 9. Phase 6b: SAT-Based Configuration

### PR: Add Feature Model Configuration with SAT-Based Propagation
**Commit:** `b24b32f` — 10 files, +1,765 lines

**Human prompt (line 5863):**
```
> I'd like to have the ability to configure a feature model...
> with the idea of maintaining the state of selected/deselected/unselected.
> Ideally there is automated propagation of configurations' choices
> to other features (leveraging SAT and facilities)
```

**The three-stage API learning loop — the aha moment:**

**Stage 1: Abstract class error**
```
[ERROR] ConfigurationVariable is abstract; cannot be instantiated
[ERROR] cannot find symbol: variable OpSelection
```

**Stage 2: javap to the rescue**
```
Agent: $ javap -classpath FAMILIAR-Standalone-*.jar \
         fr.familiar.variable.ConfigurationVariable
→ "public abstract class ConfigurationVariable extends VariableImpl"

Agent: $ javap -classpath FAMILIAR-Standalone-*.jar \
         fr.familiar.variable.ConfigurationVariableSPLOTImpl
→ "public class ConfigurationVariableSPLOTImpl extends ConfigurationVariable"

Agent: $ javap ... org.xtext.example.mydsl.fml.OpSelection
→ Found it! OpSelection is in the Xtext-generated package
```

**Stage 3: Factory method discovery**
```
Agent: $ javap ... fr.familiar.parser.ConfigurationVariableFactory
→ "public static ConfigurationVariableFactory INSTANCE"
→ "public ConfigurationVariable mkFeatureIDE(...)"
```

**Resulting code:**
```java
// ConfigurationService.java (475 lines)
public Map<String, Object> selectFeature(String sessionId, String featureName) {
    ConfigurationVariable config = getConfiguration(sessionId);
    config.applySelection(featureName, OpSelection.SELECT);
    return buildStateResponse(sessionId);  // includes propagated state
}

public Map<String, Object> autoComplete(String sessionId, String mode) {
    ConfigurationVariable config = getConfiguration(sessionId);
    FeatureModelVariable fmv = getFm(sessionId);
    if ("max".equals(mode)) config.autoComplete(AutoConfMode.MAX, fmv);
    else if ("min".equals(mode)) config.autoComplete(AutoConfMode.MIN, fmv);
    else config.autoComplete(AutoConfMode.RANDOM, fmv);
    return buildStateResponse(sessionId);
}
```

**Why this is the most impressive episode:**
1. The agent learned a completely undocumented API through iterative compilation failures
2. Each error led to a `javap` investigation that narrowed the hypothesis space
3. The final code correctly uses `OpSelection.SELECT/DESELECT/UNSELECT`, `ConfigurationVariableFactory`, and `AutoConfMode` — all discovered autonomously
4. The frontend implements tri-state checkboxes (selected/deselected/unselected) with proper visual feedback
5. This is the core SPL configuration workflow — and it works correctly

---

## 10. Phase 6c: Dead Features & False Optionals

### PR: Add Feature Model Analysis
**Commit:** `a8b76c6` — 5 files, +294 lines

**Human prompt (line 7960):**
```
> add a button "analyze" that will call isValid, falseOptionals, deadFeatures
> and pinpoint somehow the information (isValid as an external indicator,
> falseOptionals by highlighting involved features in yellow like a warning,
> and dead features in red)
```

**Agent's implementation (no hesitation — it knows these concepts):**

```java
// FamiliarInterpreterService.java
public Map<String, Object> analyzeFeatureModel(String sessionId, String variableId) {
    FeatureModelVariable fmv = getFeatureModel(sessionId, variableId).get();

    boolean isValid = fmv.isValid();

    Set<String> deads = fmv.deads();           // Features that can NEVER be selected
    Set<String> fo = fmv.falseOptionalFeatures(); // Appear optional but are forced

    return Map.of("isValid", isValid,
                  "deadFeatures", deads,
                  "falseOptionals", fo);
}
```

Frontend rendering:
```tsx
// FeatureModelTree.tsx
{deadFeatures.includes(name) &&
  <span className="badge dead">DEAD</span>}      // Red
{falseOptionals.includes(name) &&
  <span className="badge false-opt">FALSE OPT</span>}  // Yellow
```

**Why this matters for the variability community:**
- Dead features and false optionals are key FM analysis concepts from Benavides et al.'s taxonomy
- The agent assigns the correct visual semantics (red = problem, yellow = warning)
- It uses `fmv.deads()` and `fmv.falseOptionalFeatures()` — methods it discovered via `javap`, not documentation
- The prompt *names* the operations but does not explain them; the agent already "knows" what they mean

---

## 11. Phase 6d: Variant Derivation

### PR: Add Project Derivation with Template Engine
**Commit:** `f500b50` — 24 files, +5,508 lines

**Human prompt (Webfml.md, line 14869):**
```
> create a new hello world project, but this time for a visual thing like SVG,
> with 3 or 4 features... when deriving we could well "see" the result (eg a SVG variant)
```

**What the agent designed from scratch (no existing implementation to copy):**

```java
// TemplateEngine.java (386 lines) — full recursive descent parser
private static final Pattern IF_START = Pattern.compile("\\{\\{#if\\s+(\\w+)\\s*\\}\\}");
private static final Pattern UNLESS_START = Pattern.compile("\\{\\{#unless\\s+(\\w+)\\s*\\}\\}");
private static final Pattern ELSE_TOKEN = Pattern.compile("\\{\\{#else\\s*\\}\\}");

public String process(String content, Set<String> selectedFeatures,
                      Set<String> deselectedFeatures) {
    List<Token> tokens = tokenize(content);
    // Recursive descent evaluation with nested conditional support
    processTokens(tokens, position, result, selectedFeatures, deselectedFeatures, null);
    return result.toString();
}
```

**The Robot Avatar SVG — a working SPL product:**
```svg
<!-- robot.svg — the agent created this example project -->
{{#if Antenna}}
<line x1="100" y1="45" x2="100" y2="15" stroke="#666" stroke-width="4"/>
<circle cx="100" cy="12" r="8" fill="#ff5722"/>
{{/if}}
{{#if Hat}}
<rect x="60" y="35" width="80" height="20" rx="3" fill="#2196f3"/>
{{/if}}
```

The derivation pipeline:
1. User selects features in the configurator
2. `DerivationService` maps selected features → template variable bindings
3. `TemplateEngine` processes `{{#if Feature}}` blocks in all project files
4. Live preview renders the resulting SVG in real-time

**Why this is a genuine research contribution:**
- Template-based product derivation is a well-known SPL concept, but FAMILIAR never had it
- The agent designed the template syntax, the parser, the evaluation engine, AND the visual demo
- The live SVG preview demonstrates the approach end-to-end
- This was implemented from a conceptual description — no existing code to learn from

---

## 12. The Numbers

### Before / After

| Dimension | Before (2021) | After (Jan 10, 2026) |
|-----------|--------------|---------------------|
| Modules | 26 | 12 (−54%) |
| Files | 7,356 | 3,722 (−49%) |
| Java files | 1,069 | 838 (−22%) |
| Bundled JARs | 29 | 16 (−45%) |
| Build system | Tycho 0.23.1 / Java 6 | Tycho 4.0.4 / Java 11 |
| Web stack | Play 2.x + AngularJS 1.x | Spring Boot 3 + React 18 |
| Apple Silicon | No | Yes |
| Compilable | **No** | **Yes** |
| Tests runnable | **No** | **958 tests, 860 passing** |
| FM visualization | No | Yes |
| SAT configuration | No | Yes |
| Dead feature analysis | No | Yes |
| Variant derivation | No | Yes |

### Human Effort

| Metric | Value |
|--------|-------|
| Human prompts | 126 |
| Lines of code written by human | **0** |
| Approvals ("yes proceed") | 3 |
| Bug reports (just pasting errors) | 13 |
| Domain corrections | 1 (KSynthesis cross-project context) |
| Median time between prompts | ~8 min |

### Agent Effort

| Metric | Value |
|--------|-------|
| Tool calls | 1,765 |
| Errors self-corrected | 240 |
| Files read | 322 |
| Files edited | 453 |
| Bash commands | 775 |
| javap decompilations | 3+ |
| Explore agents launched | 3 |
| Plans created | 3 |
| Transcript lines | 28,682 |

### Timeline

```
Jan 6  17:38  "I'd like to make it run with modern Java"
       21:54  ✓ FAMILIAR compiles on Java 11 (commit e397412)
       22:15  ✓ SAT4J fixed (commit 520a527)
Jan 7  13:49  ✓ 958 tests running, baseline established
       14:30  ✓ TVL removed (-2,245 lines)
       15:42  ✓ GUI/Prefuse removed (-113,862 lines)
       18:09  ✓ Major cleanup (-518,883 lines)
       19:44  ✓ WebFML modernized (Spring Boot + React)
       23:10  ✓ KSynthesis aligned
Jan 8  00:25  ✓ KSynthesis integration in web UI
       10:47  ✓ FM visualization with groups + constraints
       19:43  ✓ Thread-safety fix for interpreter
       22:24  ✓ SAT-based configuration (475 lines)
Jan 9  18:49  ✓ Dead features + false optionals analysis
Jan 10 00:15  ✓ Template-based variant derivation (386 lines)
       01:03  ✓ Live configurator with SVG preview
```

**Total wall-clock time: ~4 days**
**Active interaction time: ~12–15 hours (estimated from prompt timestamps)**

---

*All transcripts (28,682 lines), commits (34), and analysis scripts are available in the replication package.*
