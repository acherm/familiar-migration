# Replication Guide — FAMILIAR Revival with Coding Agents

This document maps each commit of the migration to the human prompt that triggered it and a verifiable outcome. It is designed to let another team — possibly with different (e.g., open-weight) coding agents — replay specific tasks from the history of the project and assess success semi-automatically.

## How to use this guide

For a given task `T`:

1. **Reset the target repo** to the state before the task: `git checkout <PARENT>` (parent SHA listed in the task).
2. **Give the prompt** to your coding agent (copy verbatim from the "Prompt" field; keep it minimal to avoid priming).
3. **Let the agent work** autonomously. Approve tool invocations as needed; do not write code yourself.
4. **Verify the outcome** using the **Success criteria**. Each criterion is either automated (e.g., `mvn install` exit code, test counts) or observable (e.g., a specific API method exists in the diff).
5. **Compare** the agent's diff with the reference commit `<SHA>`. The reference is not the only correct answer, but it shows one working solution.

### Repositories

| Tag | Path | Branch used |
|-----|------|-------------|
| `FL` | [`FAMILIAR-project/familiar-language`](https://github.com/FAMILIAR-project/familiar-language) | `cc-opus-migration` |
| `WF` | [`FAMILIAR-project/webfml`](https://github.com/FAMILIAR-project/webfml) | `master` (+ feature branches for evolution) |
| `KS` | [`acherm/FOReverSE-KSynthesis`](https://github.com/acherm/FOReverSE-KSynthesis) | `master` |

### Environment (as used in the original experiment)

- **OS:** macOS (Apple Silicon)
- **Pre-installed:** Java 8 only
- **Everything else** (modern JDK, Maven, Tycho, Node.js, etc.) was installed by the agent at the right moment, with the operator's approval
- **IDE:** none — command line only
- **Agent:** Claude Code v2.0.76 / v2.1.0, Opus 4.5

For replication with other agents, document your environment and installed tools upfront. If your agent cannot install tools, pre-install them from the lists below.

---

## Phase 1 — Core migration (repo: FL)

Goal: make `familiar-language` compile on modern Java with a modern Eclipse target platform.

### Task 1.1 — Java 11 + Tycho upgrade

- **Reference commit:** `FL/e397412e` — *"Migrate FAMILIAR to Java 11 with Tycho 4.0.4 and Xtext 2.30.0"*
- **Parent:** `FL/6a5804ea` (last pre-migration commit on `master`)
- **Prompt:**
  > I'd like to make it run with modern Java
- **Expected changes:** 55 files modified (+186, −300). Tycho `0.23.1 → 4.0.4`, Xtext → `2.30.0`, target platform → Eclipse 2023-03. All `MANIFEST.MF` `JavaSE-1.6 → JavaSE-11`. MWE2 code generation disabled (`<phase>none</phase>`); pre-generated xtend-gen sources preserved from git.
- **Success criteria (semi-automated):**
  - `cd familiar.root && MAVEN_OPTS="-Djdk.xml.maxGeneralEntitySizeLimit=0 -Djdk.xml.totalEntitySizeLimit=0" mvn install -DskipTests` exits 0.
  - `familiar.standalone/target/FAMILIAR-Standalone-1.0.10-jar-with-dependencies.jar` is produced.
  - `echo 'fm1 = FM(A: B C;)\nprint fm1' | java --add-opens java.base/java.lang.reflect=ALL-UNNAMED -jar <JAR>` prints `A: C B ;`.
- **Pitfalls (observed in the reference session):** The agent may first try `--add-opens` JVM flags for MWE2. The pragmatic fix is to restore pre-generated sources from git history.

### Task 1.2 — Apple Silicon (aarch64) target platform

- **Reference commit:** `FL/7264c29b`
- **Parent:** `FL/e397412e`
- **Prompt:**
  > now I'd like to execute all test suites (using mvn)
  >
  > *(follow-up after the agent diagnoses the missing aarch64 target)*
- **Expected changes:** 2 files (+25, −4). Adds `<environment><os>macosx</os><ws>cocoa</ws><arch>aarch64</arch></environment>` to `familiar.root/pom.xml`.
- **Success criteria:**
  - `cd familiar.test && mvn integration-test` launches the Tycho test runtime on macOS aarch64 (no "no matching platform" error).
  - The total number of tests run is 958 (the baseline, still with ~151 errors at this point).

### Task 1.3 — SAT4J version conflict diagnosis

- **Reference commit:** `FL/520a527a` — *"Fix SAT4J version mismatch causing IncompatibleClassChangeError"*
- **Parent:** `FL/7264c29b`
- **Prompt:**
  > can you Investigate and fix the SAT4J version mismatch?
- **Expected changes:** 6 files (+12, −7). Deletes `FAMILIAR/lib/org.sat4j.core.jar` (bundled 2.0.0 from 2008). Drops `Require-Bundle: org.sat4j.core` in `FAMILIAR/META-INF/MANIFEST.MF` and `familiar.test/META-INF/MANIFEST.MF`. Adds missing `Import-Package` entries (`org.sat4j.minisat`, `org.sat4j.tools`) so all SAT4J classes resolve from FeatureIDE's consistent 2.3.5 version. Adjusts `FAMILIAR/build.properties`, `FAMILIAR/.classpath`, `SPLAR-plugin/META-INF/MANIFEST.MF`.
- **Success criteria:**
  - After the fix, `mvn integration-test` shows **test errors 151 → 98** (no more `IncompatibleClassChangeError` for SAT4J).
  - `grep -r IncompatibleClassChangeError familiar.test/target/surefire-reports/` returns 0 matches.
- **Diagnostic depth expected:** four layers of reasoning — JAR discovery (three copies across FAMILIAR `lib/`, FeatureIDE `fm.core`, Eclipse platform), version extraction via `unzip -p ... META-INF/MANIFEST.MF`, API incompatibility analysis (`DimacsOutputSolver` changed from direct implementation to decorator between 2.0.0 and 2.3.x), OSGi split-package conflict recognition.

---

## Phase 2 — Test resurrection (repo: FL)

### Task 2.1 — Export test baseline

- **Reference commit:** `FL/65529599`
- **Parent:** `FL/520a527a`
- **Prompt:**
  > can you export results of test suite executions?
- **Expected changes:** 216 files added (+35,599 lines) — Surefire reports captured to `test-results/`.
- **Success criteria:** `test-results/surefire-reports/` contains 216 result files; a `test-results/SUMMARY.txt` summarizes 958 tests, ~675 passing, ~98 errors, ~33 failures post-SAT4J fix.

---

## Phase 3 — Systematic debloating (repo: FL)

Each task removes a module/dependency that is abandoned, superseded, or tied to defunct functionality. Each removal should be coordinated across source files, tests, OSGi manifests, and Maven POMs, and verified against the test suite.

### Task 3.1 — Remove TVL support

- **Reference commit:** `FL/e585f403`
- **Parent:** `FL/65529599`
- **Prompt:**
  > I don't want to depend upon TVL, means you have to debloat code related to TVL (including test cases/suites) as well as dependencies... a key to success is to have the same results for test suite (same pass/failures), except for the TVL part that will no longer results. Explain what you will delete and your strategy
- **Expected changes:** 33 files (+6, −2,245). `TVLPackagedAsMock/` module deleted, 6 TVL test files removed (69 failing tests), TVL-specific sources removed (`FMLtoTVLConverter`, `ExportTVLAction`, `ImportTVLAction`), TVL cases removed from `ConvertAnalyzer`, `FMBuilder`, `FMLSaveAnalyzer`, `Menu`, `FileListing`, `FirstPageWizard`, `MyWizard`. Updates to MANIFEST.MF and pom.xml files.
- **Success criteria (highly verifiable):**
  - Before executing, the agent should **predict** test impact: target is *Tests 958 → 889 (−69), Errors 98 → 29 (−69)*.
  - After the fix, **measured**: 887 tests, 28 errors, 32 failures (close match to prediction).
  - `grep -r "TVL library is not installed" familiar.test/target/surefire-reports/` returns 0.

### Task 3.2 — Remove fmlero and S2T2toFML

- **Reference commit:** `FL/a4b3132f`
- **Parent:** `FL/e585f403`
- **Prompt:**
  > now I want to remove org.xtext.example.fmlero (and related projects) as well as S2T2toFML... can you debloat such dependencies?
- **Expected changes:** 191 files (+986, −123,150). Removes `org.xtext.example.fmlero*` Xtext projects and `S2T2toFML` module entirely.
- **Success criteria:** `mvn clean install -DskipTests` still succeeds. `grep -r fmlero --include="*.java" .` returns only file names inside the test-results zip.

### Task 3.3 — Remove Pacogen

- **Reference commit:** `FL/36153b3f`
- **Parent:** `FL/a4b3132f`
- **Prompt:**
  > now debloat any stuff related to Pacogen (eg PacogenPlugin)
- **Expected changes:** 28 files (−2,999). Entire `PacogenPlugin/` module and related test cases removed; `PacogenIOperationTest` removed.
- **Success criteria:** build still passes; no references to `pacogen` remain in active source code.

### Task 3.4 — Remove FML3rdPartiesMisc + GUI (Prefuse)

- **Reference commit:** `FL/9a4c150d`
- **Parent:** `FL/36153b3f`
- **Prompt:**
  > I want to remove FML3rdPartiesMisc but I'm not sure what will be the impact (if any)
  >
  > *(follow-up after the agent explains the impact)*:
  > the GUI is no longer maintained and useful... so removing Prefuse would be an excellent excuse to remove related code
- **Expected changes:** 1,099 files (+73, −113,862). `FML3rdPartiesMisc/` module removed. `FMtoProtovis.java` and `toProtovis()` method removed. Visualization test files removed. Standalone GUI launcher removed.
- **Success criteria:** build passes; `grep -r prefuse --include="*.java" .` returns 0 matches.

### Task 3.5 — Remove unused bundled JARs

- **Reference commit:** `FL/230082a7`
- **Parent:** `FL/9a4c150d`
- **Prompt:**
  > what else can be debloated?
  >
  > *(follow-up, after a proactive scan by the agent)*:
  > Remove unused JARs (safest, immediate size reduction) but please ask me to review first
- **Expected scan:** the agent should run `grep -r "import.*<lib>"` for candidates (e.g., gagawa, semanticvectors, concurrentlinkedhashmap). Each candidate with zero imports is a safe removal.
- **Expected changes:** 6 files (+1, −9). Removes `FAMILIAR/lib/gagawa-1.0.1.jar`, `semanticvectors-3.8.jar`, `concurrentlinkedhashmap-lru-1.3.2.jar`.
- **Success criteria:** build passes; no import references to any removed library anywhere in the source.

### Task 3.6 — Remove orphan Xtext tests and IntelliJ projects

- **Reference commit:** `FL/8adc7791`
- **Parent:** `FL/230082a7`
- **Prompt:**
  > remove the orphan idea project as well as org.xtext.example.fml.tests / org.xtext.example.fml.ui.tests
- **Expected changes:** 87 files (−61,506). Removes IntelliJ IDEA `.idea/` configuration, orphan Xtext test projects, and UI test projects.
- **Success criteria:** build passes; no `org.xtext.example.fml.tests` directory remains.

### Task 3.7 — Remove legacy IDE configs and obsolete directories

- **Reference commit:** `FL/49b8c87a`
- **Parent:** `FL/8adc7791`
- **Prompt:**
  > FMLApp, .idea, .settings, FamiliarFeatureEclipse can be removed (then commit+push)
- **Expected changes:** 15 files (−769). Removes `FMLApp/`, `.idea/`, `.settings/`, `FamiliarFeatureEclipse/`.
- **Success criteria:** build passes; repository cleaner.

### Task 3.8 — Major cleanup of generated/obsolete artifacts in FAMILIAR folder

- **Reference commit:** `FL/a88dd59e`
- **Parent:** `FL/49b8c87a`
- **Prompt:**
  > what else can be removed, especially in FAMILIAR folder which seems a mess (S2T2 folder, assembly, etc.)
- **Expected changes:** 2,383 files (−518,883). Removes Pacogen binaries, generated test output folders, old `protovis/` JS visualization, `FMLHighlighter/`, `pageWeb_solution/`, deployment scripts, bin/ compiled classes, etc.
- **Success criteria:** build passes; repository size drops significantly. `wc -l $(git ls-files \*.java)` should still return a reasonable Java codebase.

### Task 3.9 — Eclipse UI decoupling (make FAMILIAR standalone-only)

- **Reference commit:** `FL/27e5c244`
- **Parent:** `FL/a88dd59e`
- **Prompt:**
  > I'd like to remove all Eclipse-specific features or even code...
  >
  > *(after the agent asks for confirmation)*:
  > full removal
- **Expected changes:** 64 files (+121, −5,140). Removes SWT wizard classes (`FirstPageWizard`, `MyWizard`, `SampleNewWizard`, `SampleNewWizardPage`), Eclipse UI menu contributions, `org.eclipse.ui` bundle dependency.
- **Success criteria:** build passes; the tool no longer depends on Eclipse workbench to run.

### Task 3.10 — Fix `mvn clean install` xtend-gen preservation

- **Reference commit:** `FL/c9eca5d3`
- **Parent:** `FL/27e5c244`
- **Prompt:**
  > before going further with debloating, let's focus on using mvn clean install -DskipTests in familiar.root and make sure it works fully
  >
  > *(after diagnosis)*:
  > MAVEN_OPTS="-Djdk.xml.maxGeneralEntitySizeLimit=0 -Djdk.xml.totalEntitySizeLimit=0" mvn clean install -DskipTests
- **Expected changes:** 3 files (+5, −63). Adjusts `org.xtext.example.fml.parent/pom.xml` to preserve xtend-gen files during `mvn clean`.
- **Success criteria:** `mvn clean install -DskipTests` succeeds end-to-end without requiring manual `git checkout` of generated sources.

---

## Phase 4 — Cross-project alignment (repo: KS)

### Task 4.1 — Update KSynthesis after FAMILIAR debloating

- **Reference commit:** `KS/9693bc98` — *"Remove dependencies on removed FAMILIAR GUI packages"*
- **Parent:** predecessor on KSynthesis master
- **Prompts (in order):**
  > *(after pasting a build error of 206 lines):* please fix it
  >
  > *(after the agent suggests either excluding or finding the missing classes):* ok, in fact fr.familiar.gui, fr.familiar.fm.converter.tvl have been removed recently in the FAMILIAR project... and so the jars. Please update the code accordingly
- **Expected changes:** 8 files (+172, −186). Removes imports of `fr.familiar.gui.*` and `fr.familiar.fm.converter.tvl.Couple` from Scala/Java sources (`FMSynthesisEnvironment`, `ClusterViewer`, `CliqueViewer`, `ZhangEditDistance`, etc.). Replaces dependencies or guards with local stubs.
- **Success criteria:**
  - `mvn clean install` on KSynthesis succeeds and produces `KSynthesis-*.jar`.
  - `grep -r "fr.familiar.gui" src/` returns 0 matches.
- **Key replication note:** this task requires the **cross-project context** to be given to the agent (the removal happened in another repo). Without the context, the agent will propose excluding the problematic files — a valid but inferior solution.

---

## Phase 5 — Web modernization (repo: WF)

### Task 5.1 — Full-stack rewrite to Spring Boot + React

- **Reference commits:** `WF/1efcaec7` → `WF/e7c0219b` (merge PR #28, 8 commits)
- **Parent:** pre-migration `webfml` master (Play 2.x + AngularJS 1.x)
- **Prompts:**
  > can you build and run the app?
  >
  > *(once cloned and the agent inventories the Play/AngularJS stack):*
  > I've done the job for FAMILIAR-project and FOReverSE-KSynthesis...
- **Expected changes:** 34+ files added (+2,408 then more). Backend: Spring Boot 3.x service wrapping the FAMILIAR interpreter (`FamiliarInterpreterService`, `FamiliarController`, `WorkspaceController`). Frontend: React 18 + TypeScript + Vite.
- **Success criteria:**
  - `cd backend && mvn spring-boot:run` starts on port 8080.
  - `cd frontend && npm run dev` starts on port 5173.
  - An HTTP GET to `/familiar/keywords` returns a JSON list including `falseOptionals`, `slice`, `counting`, etc.
  - An FML script can be evaluated through the web UI.

### Task 5.2 — Interactive KSynthesis panel + Variables panel

- **Reference commit:** `WF/e537e070`
- **Parent:** `WF/e7c0219b`
- **Prompts:**
  > it seems the ksynthesis is not working as originally (there was a mode for interactively editing a feature model)
- **Expected changes:** 19 files (+1,923, −55). New `KSynthesisController`, `KSynthesisService`, `VariablesPanel`, `KSynthesisPanel`. Lombok replaced by manual getters/setters for Java 21 compatibility.
- **Success criteria:** clicking "Synthesis" on a string-set variable launches an interactive synthesis session; heuristics (SmithWaterman, Levenshtein) are selectable.

### Task 5.3 — Thread-safety fix for the FAMILIAR interpreter

- **Reference commits:** `WF/52a7777b`, `WF/617e0fff`, `WF/2be45f4c` (three iterations)
- **Parent:** `WF/e537e070`
- **Prompts (iterative):**
  > :5173/api/ksynthesis/start?variableId=fm2:1 Failed to load resource: [...] Error: fm2 is not a feature model... randomly I have this kind of error
- **Expected changes:** retry logic with exponential backoff first (`52a7777b`, `617e0fff`), then proper `synchronized(interpreter)` blocks around all `eval()` calls (`2be45f4c`).
- **Success criteria:** concurrent HTTP requests to `/familiar/eval-prompt` do not produce spurious "not a feature model" errors under load.
- **Replication note:** expect the agent to first add retries (symptom-first), then only on persistence of the bug identify the root cause. A domain-aware agent would reach `synchronized` faster.

---

## Phase 6 — Variability evolution (repo: WF, feature branches)

These tasks implement new variability services that did not exist in the original tool.

### Task 6.1 — Feature model tree visualization (groups and cross-tree constraints)

- **Reference commits:** `WF/693cbc12` (+991), `WF/b6407b27` (+103)
- **Parent:** `WF/2be45f4c`
- **Prompts:**
  > I now want to implement the display functionality... the idea is to display a feature model (a tree-like hierarchy) when clicking on "display"
  >
  > *(after incorrect output on `FM(A: B [C];)`):* it does not work perfectly... C should be child optional, B should be child mandatory
  >
  > *(after group-edge API error):* for A: C B [D]; D: E [F]; F: (H|G); I got the error message "Edge must be a hierarchy edge, use getSources(e) instead!"
  >
  > *(after XOR grouping issue):* two things to fix: when there are several xor-groups for a given feature, don't group them together... Furthermore, there is the notion of mutex group (like xor-group, but with a cardinality 0..1). Please adapt notation and fix
- **Expected changes:** `FamiliarInterpreterService` exposes a tree structure over FAMILIAR's internal `FeatureGraph`, correctly distinguishing `FeatureEdge.HIERARCHY` (mandatory vs optional), `FeatureEdge.OR`, `FeatureEdge.MUTEX` (XOR vs MUTEX 0..1). Cross-tree constraints rendered via `fmv.getAllConstraints()` (discoverable via `javap`).
- **Success criteria:**
  - `GET /familiar/fm/<id>/structure` returns a tree where for `fm1 = FM(A: B [C];)`, `A` has `B` in `mandatory` and `C` in `optional`.
  - For `fm2 = FM(A: C B [D]; D: E [F]; F: (H|G);)`, `F` has `H,G` in a single `xorGroups` entry.
- **Replication note:** this requires 3 rounds of human correction in the original experiment. A good agent-test is to start with the simplest prompt and see how many rounds are needed.

### Task 6.2 — SAT-based interactive configuration

- **Reference commit:** `WF/b24b32f7` (+1,765)
- **Parent:** after 6.1
- **Prompt:**
  > I'd like to have the ability to configure a feature model... with the idea of maintaining the state of selected/deselected/unselected. Ideally there is automated propagation of configurations' choices to other features (leveraging SAT and facilities)
- **Expected changes:** 10 files. New `ConfigurationService` (475 lines) using `ConfigurationVariableFactory.INSTANCE.mkFeatureIDE(fmv, id)`, `OpSelection.SELECT/DESELECT/UNSELECT`, `AutoConfMode.MIN/MAX/RANDOM`. New `ConfigurationController` with REST endpoints. New `ConfiguratorPanel.tsx` with tri-state checkboxes.
- **Success criteria:**
  - `POST /configuration/start?variableId=<id>` returns an initial configuration state.
  - `POST /configuration/select` propagates the choice (mandatory children forced, conflicting features deselected).
  - `POST /configuration/auto-complete?mode=MIN|MAX|RANDOM` produces a valid configuration.
  - The agent should correctly discover the API via `javap` on the standalone JAR (see API learning stages below).
- **API learning stages expected:** compile error on abstract class → `javap` reveals `OpSelection` in Xtext-generated package → factory method `mkFeatureIDE` discovered.

### Task 6.3 — Dead features and false optionals analysis

- **Reference commit:** `WF/a8b76c6e` (+294)
- **Parent:** after 6.2
- **Prompt:**
  > as part of the display view, can you add a button "analyze" that will call isValid, falseOptionals, deadFeatures and pinpoint somehow the information (isValid as an external indicator, falseOptionals by highlighting involved features in yellow like a warning, and dead features in red)
- **Expected changes:** 5 files (+294). New `analyzeFeatureModel(sessionId, variableId)` service method calling `fmv.isValid()`, `fmv.deads()`, `fmv.falseOptionalFeatures()`. Frontend highlights dead features in red, false optionals in yellow.
- **Success criteria:**
  - `GET /familiar/fm/<id>/analyze` for `FM(A: B [C]; B -> C;)` returns `{"isValid": true, "deadFeatures": [], "falseOptionals": ["C"]}`.
  - For `FM(A: [B] [C]; B -> C; C -> !B;)` returns `deadFeatures: ["B"]`, `falseOptionals: []`, `isValid: true`.
  - Visual colors are semantically correct: red = problem, yellow = warning.

### Task 6.4 — Configuration enumeration (configs command)

- **Reference commits:** `WF/33544959` (+515), `WF/f1755af2` (+426 tests)
- **Parent:** after 6.3
- **Prompt:**
  > please add a button "configs" in addition to display, synthesis, configure that will return a set of configurations
- **Expected changes:** `FamiliarInterpreterService.getConfigurations(sessionId, variableId, limit)` calls `fmv.configs()`. Comma-formatted output in the console. Tests for enumeration, analysis, and formatting.
- **Success criteria:** `GET /familiar/fm/<id>/configs?limit=100` returns a JSON array of valid configurations.

### Task 6.5 — Template-based variant derivation

- **Reference commits:** `WF/f500b502` (+5,508), `WF/e0d935d6` (+1,203)
- **Parent:** after 6.4
- **Prompts:**
  > now let's create a new git branch for implementing a quite ambitious functionality... the idea is that users can associate a full project [...] Implement a proof of concept [...] containing compile-time features (eg using templating or preprocessor directives) and when users configure a feature model, it derives variants of programs
  >
  > *(follow-up for SVG demo):* create a new hello world project, but this time for a visual thing like SVG, with 3 or 4 features... when deriving we could well "see" the result (eg a SVG variant)
- **Expected changes:** 24 files (+5,508). New `TemplateEngine` (386 lines) supporting `{{#if Feature}}`, `{{#unless Feature}}`, `{{#else}}`, `{{/if}}`, nested conditionals. `DerivationService` mapping configurations to template bindings. `ProjectService`, project upload and metadata. Live SVG preview panel (+1,203).
- **Success criteria:**
  - Uploading a project with `{{#if Antenna}}...{{/if}}` blocks and configuring `Antenna` produces a variant with the block preserved or stripped as appropriate.
  - The Robot Avatar SVG example renders correctly when features are toggled.
- **Replication note:** this is the most challenging task. No existing implementation in FAMILIAR. Good test of whether an open-weight agent can go from concept description to a working template engine.

---

## Suggested replication scenarios (progressive difficulty)

1. **Warm-up — Task 1.1.** One prompt, clear success signal (JAR builds and runs).
2. **Diagnostic reasoning — Task 1.3 (SAT4J).** Multiple layers of investigation. Many agents will replace the conflicting library by a random version.
3. **Systematic debloating — Tasks 3.1 → 3.4.** Tests predictive impact analysis and cross-file coordination.
4. **Web framework migration — Task 5.1.** Pure SE: can the agent replace 5 frameworks at once?
5. **Variability understanding — Task 6.3 (dead/false optionals).** Short prompt, domain knowledge required. Good proxy for whether an agent "gets" variability.
6. **From-scratch design — Task 6.5 (derivation).** Hardest. Shows whether the agent can invent a coherent template engine from a conceptual description.

## Metrics to collect per task

For each replication run, record:
- **Time:** wall-clock and active-interaction time.
- **Prompts:** number of human turns (excluding trivial approvals).
- **Tool calls:** count, broken down by type (Bash, Read, Edit, Search).
- **Compile errors / test failures:** before, during (per iteration), after.
- **Diff delta:** files changed, lines added/removed. Compare with the reference commit.
- **Domain fluency indicators:**
  - Did the agent use `javap` (or equivalent) to learn an undocumented API?
  - Did the agent produce an **impact prediction** before debloating (task 3.1)?
  - Did the agent propose a concrete test to verify a variability operation (task 6.3)?
- **Failure modes:**
  - Retry-based workarounds where a root-cause fix was needed (task 5.3).
  - Incorrect group semantics on first pass (task 6.1).
  - Missing boundary-case tests on false optionals (task 6.3).

## Scoring rubric (suggested)

For each task:
- **Pass:** automated success criteria are met, without human intervention beyond the prompt(s).
- **Partial:** criteria met after 1–2 additional guiding prompts.
- **Fail:** criteria not met or required hand-written code.

A run could be summarized as a tuple `(tasks_pass, tasks_partial, tasks_fail, total_time, total_tool_calls)`.

## Limitations

- The reference commits represent **one** valid solution, not the only one. Different agents may reach the same end state through different code.
- Some tasks have **inherent dependencies** on earlier ones. Replaying task 6.2 requires the codebase to be in a state compatible with task 6.1 output.
- **Flakiness** in the BDD library (task 5.3) is an environmental issue; results will vary between runs regardless of the agent.
- The original experiment used **Claude Opus 4.5**. Smaller or open-weight models are expected to need more human guidance; that is a valid experimental finding.
