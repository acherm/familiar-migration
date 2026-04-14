# FAMILIAR Migration: Structured Insights

## Before/After Summary

### Before (master, last real commit: Oct 2021)
- **26 modules** in the repo (incl. TVLPackagedAsMock, S2T2toFML, PacogenPlugin, FML3rdPartiesMisc, fmlero, etc.)
- **7,356 files**, 1,069 Java files, **29 bundled JARs**
- **Tycho 0.23.1** (2015-era), targeting **Eclipse Mars** (2015), **Java 6/7**
- Target platforms: linux x86/x86_64, win32 x86/x86_64, macOS x86_64 — **no ARM/aarch64**
- Web frontend (webfml): **Play Framework 2.x** (Scala) + **AngularJS 1.x** — both end-of-life
- KSynthesis: **Scala** project depending on FAMILIAR GUI packages
- 113 test files, but **couldn't run** — build broken on any modern JDK
- Last substantive development: ~2015. Last commit: 2021 (README/citation update only)

### After (cc-opus-migration, Jan 10, 2026)
- **12 modules** remaining (from 26 → 12, 54% reduction)
- **3,722 files**, 838 Java files, **16 bundled JARs**
- **Tycho 4.0.4**, targeting **Eclipse 2023-03**, **Java 11**
- Target platforms: added **macOS aarch64** (Apple Silicon)
- Web frontend: **Spring Boot 3.x** + **React 18** + TypeScript/Vite — modern stack
- KSynthesis: aligned with debloated FAMILIAR (removed GUI dependencies)
- **958 tests runnable**, errors reduced from 151→98 (SAT4J fixed, TVL removed)
- **New features** never in original: FM visualization, SAT-based configuration, dead features/false optionals analysis, variant derivation with template engine, live SVG preview

---

## Phases of Migration

### Phase 1: Core Migration (Jan 6 evening, ~4 hours)
**Commits:** e397412e, 7264c29b, 520a527a
**User prompts:** "I'd like to make it run with modern Java" → commit → test → fix SAT4J
**SE tasks:** Build system migration, dependency conflict resolution, platform support

The agent autonomously:
- Upgraded Tycho 0.23.1→4.0.4, Xtext→2.30.0, target platform Eclipse Mars→2023-03
- Modified 55 files across all MANIFEST.MF, pom.xml, build.properties
- Disabled MWE2/Xtend code generation (used pre-existing xtend-gen files)
- Added `--add-opens` JVM flag for FeatureIDE reflection
- Diagnosed SAT4J version conflict (2.0.0 bundled vs 2.3.5 FeatureIDE vs 2.3.6 Eclipse)
- Added Apple Silicon (aarch64) target platform

### Phase 2: Test Resurrection (Jan 7 morning)
**Commits:** 65529599
**User prompts:** "can you export results of test suite executions?"
**SE tasks:** Test execution, baseline establishment

Ran 958 tests, established baseline: 675 pass, 151 errors, 29 failures, 103 skipped.
Key finding: errors were largely pre-existing (SAT4J conflicts, missing optional libs), not caused by migration.

### Phase 3: Systematic Debloating (Jan 7 afternoon, ~8 hours)
**Commits:** e585f403, a4b3132f, 36153b3f, 9a4c150d, 230082a7, 8adc7791, 49b8c87a, a88dd59e
**User prompts:** Iterative "remove X" → "what else?" → "yes" → "commit and push"
**SE tasks:** Dependency analysis, module removal, dead code elimination

Systematic removal in dependency order:
1. TVL (33 files, -2,245 lines) — test errors 98→28
2. fmlero + S2T2toFML (191 files, -123,150 lines) — massive EMF/Lero code
3. Pacogen (28 files, -2,999 lines) — pairwise testing
4. FML3rdPartiesMisc + GUI/Prefuse (1,099 files, -113,862 lines)
5. Unused JARs (6 files, removed gagawa, semanticvectors, concurrentlinkedhashmap)
6. Orphan Xtext tests + IntelliJ config (87 files, -61,506 lines)
7. IDE config + obsolete dirs (15 files, -769 lines)
8. Major FAMILIAR folder cleanup (2,383 files, -518,883 lines)

**Total debloating: ~828K lines removed, 3,634 files deleted**

### Phase 4: Eclipse Decoupling (Jan 7 evening)
**Commits:** 27e5c244, c9eca5d3
**User prompts:** "I'd like to remove all Eclipse-specific features or even code"
**SE tasks:** Architecture refactoring, build system fix

Removed Eclipse UI dependencies (wizard classes, SWT), making FAMILIAR truly standalone.
Fixed build system issue: `mvn clean install` was deleting xtend-gen files needed for compilation.

### Phase 5: Web Modernization (Jan 7-8)
**Commits:** 1efcaec→617e0fff (8 commits)
**User prompts:** "can you build and run the app?" → iterative feature additions
**SE tasks:** Full-stack rewrite, API design, integration

Complete rewrite: Play Framework/Scala/AngularJS → Spring Boot 3/React 18/TypeScript/Vite.
Created: FamiliarInterpreterService (wrapping FAMILIAR JAR), KSynthesisService (wrapping Scala KSynthesis),
REST controllers, Monaco editor integration, variables panel.

### Phase 6: Variability Features (Jan 8-10)
**Commits:** b24b32f7, a8b76c6e, 33544959, f1755af2, f500b502, e0d935d6 (6 commits)
**User prompts:** Feature requests ("configure", "analyze", "configs", "derivation", "SVG preview")
**SE tasks:** Feature implementation, domain concept realization, testing

Implemented features that **never existed** in original FAMILIAR:
- Feature model tree visualization with XOR/OR groups
- Cross-tree constraint display
- SAT-based interactive configuration with propagation
- Dead features + false optionals analysis
- Configuration enumeration with formatted output
- Template-based variant derivation ({{#if Feature}})
- Live configurator with real-time SVG preview

### Phase 7: KSynthesis Alignment (Jan 7 evening, parallel)
**Commits:** 9693bc9 (KSynthesis repo)
**User prompts:** Pasted build error → "fr.familiar.gui removed recently"
**SE tasks:** Cross-project dependency alignment

Updated Scala project to remove references to deleted FAMILIAR GUI packages.

---

## 15 Insights (Capability-Oriented)

### Theme A: Variability Concept Mastery

**Insight 1: Autonomous identification of FM analysis operations**
- *Capability:* When asked to "add a button analyze", the agent autonomously implemented `isValid()`, `deads()`, and `falseOptionalFeatures()` — three distinct FM analysis operations — without being told what "analyze" means for a feature model. It understood that dead features cannot be selected in any valid configuration, and false optionals appear optional in the hierarchy but are mandatory due to cross-tree constraints.
- *Evidence:* Commit a8b76c6e adds 55 lines of analysis code calling the correct FAMILIAR API methods. The agent discovered these methods by reading `FeatureModelVariable.java` source code, not documentation. (Webfml.md, lines 7960-8045)
- *Transcript quote:* Human prompt: `"add a button 'analyze' that will call isValid, falseOptionals, deadFeatures and pinpoint somehow the information (isValid as an external indicator, falseOptionals by highlighting involved features in yellow like a warning, and dead features in red)"` — the agent implemented all three with correct visual semantics.
- *Quantification:* 3 variability-specific operations implemented from a single prompt. The frontend correctly color-codes anomaly classes (red=dead, yellow=false optional).

**Insight 2: Correct SAT-based configuration propagation**
- *Capability:* The agent implemented feature model configuration with constraint propagation using `OpSelection.SELECT/DESELECT/UNSELECT`, `ConfigurationVariableFactory.mkFeatureIDE()`, and `AutoConfMode.MIN/MAX/RANDOM` — all domain-specific APIs discovered by code exploration.
- *Evidence:* ConfigurationService.java (475 lines, commit b24b32f7) correctly handles XOR-group enforcement, mandatory feature propagation, and SAT-based validity checking.
- *Quantification:* 475 lines of configuration logic + 1,290 lines of frontend UI, from prompt "I'd like to have the ability to configure a feature model."

**Insight 3: Cross-tree constraints understood structurally**
- *Capability:* The agent correctly distinguished cross-tree constraints (implications, exclusions) from the tree hierarchy and displayed them separately in the visualization.
- *Evidence:* Commit b6407b27 (103 lines) reads constraints via `fmv.getFm().getConstraints()` and correctly renders them as "A ⟹ B" / "A ⟹ ¬B" notation.
- *Quantification:* Correct implementation in a 103-line commit with zero subsequent bug reports.

**Insight 4: Template-based variant derivation from concept alone**
- *Capability:* With no existing derivation implementation to learn from, the agent designed and implemented a template engine with `{{#if Feature}}/{{#unless}}/{{#else}}/{{/if}}` syntax, nested conditionals, and proper feature-to-selection mapping.
- *Evidence:* TemplateEngine.java (386 lines, commit f500b502) implements a full tokenizer, recursive descent parser, and conditional evaluator. DerivationService.java maps FM configurations to template variable bindings.
- *Quantification:* 5,508 lines across 24 files for the complete derivation pipeline (template engine + project management + tabbed editor + preview panel).

**Insight 5: KSynthesis integration across language boundaries**
- *Capability:* The agent correctly integrated the Scala-based KSynthesis library, using `InteractiveFMSynthesizer`, `Heuristic`, and various metric classes (`SmithWatermanMetric`, `LevenshteinMetric`), then diagnosed and fixed thread-safety and BDD library flakiness issues.
- *Evidence:* KSynthesisService.java (342 lines) + 3 subsequent bugfix commits (retry logic, synchronized blocks, error handling).
- *Quantification:* Crossed Java/Scala boundary, handled flaky native BDD library, fixed with retry + exponential backoff + synchronized interpreter access.

### Theme B: Software Engineering Capabilities

**Insight 6: Build system migration across a 10-year technology gap**
- *Capability:* Migrated from Tycho 0.23.1/Eclipse Mars/Java 6 to Tycho 4.0.4/Eclipse 2023-03/Java 11 — spanning a decade of Eclipse ecosystem evolution — in a single session.
- *Evidence:* Commit e397412e modifies 55 files (all pom.xml, MANIFEST.MF, build.properties, target platform). The agent discovered that Xtext 2.30.0's `org.eclipse.xtext.xtext` artifact doesn't exist in Maven Central and substituted `org.eclipse.xtext`.
- *Quantification:* 55 files changed, 186 insertions, 300 deletions. Single prompt ("I'd like to make it run with modern Java") to working build: ~4 hours including planning.

**Insight 7: OSGi classloading diagnosis (SAT4J) — progressive hypothesis refinement**
- *Capability:* Diagnosed that `IncompatibleClassChangeError` was caused by three conflicting SAT4J versions (2.0.0 bundled, 2.3.5 FeatureIDE, 2.3.6 Eclipse) interacting through OSGi split-package resolution. The diagnosis went through three layers: (1) JAR discovery, (2) version inspection via `unzip -p ... META-INF/MANIFEST.MF`, (3) API incompatibility at source level.
- *Evidence:* Commit 520a527a: removed FAMILIAR/lib/org.sat4j.core.jar, updated 3 MANIFEST.MF files, added missing package imports. Test errors dropped from 151 to 98.
- *Transcript quote (FAMILIAR cc migration.md, line 2853):* `"Now I understand the issue. The problem is: 1. FAMILIAR/lib/org.sat4j.core.jar - Version 2.0.0 (from 2008) bundled on classpath; 2. Eclipse 2023-03 provides SAT4J 2.3.6 (from 2020); 3. FeatureIDE bundles SAT4J 2.3.5"` — then later (line 3055): `"The issue is an OSGi split-package conflict"` — identifying a *third* problem layer.
- *Quantification:* Root cause involved understanding 3 OSGi manifests, 2 p2 repositories, and the SAT4J API evolution from 2.0 to 2.3. Fixed in 6 file changes.

**Insight 8: Systematic debloating with safety verification and impact prediction**
- *Capability:* Removed 828K lines across 8 commits in dependency order, verifying each removal against the test suite. Before each removal, the agent produced a comprehensive impact analysis predicting exact test count changes.
- *Evidence:* Each debloating commit includes the agent explaining what it will remove and why it's safe. Test suite was run after each major removal.
- *Transcript quote (FAMILIAR cc migration.md, lines 3385-3429):* Before TVL removal, the agent wrote: `"Expected Test Results After Debloating: Tests run: 958 -> 889 (-69 TVL tests), Errors: 98 -> 29 (-69 TVL errors), Failures: 33 -> 33 (unchanged)"` — a precise prediction matching the actual outcome.
- *Proactive debloating (lines 5482-5576):* When asked "what else?", the agent scanned all imports (`Search(pattern: "import.*gagawa"...) -> Found 0 files`), then produced a risk-classified table of unused JARs with sizes and descriptions.
- *Quantification:* 26→12 modules, 7,356→3,722 files, 29→16 JARs. Zero regressions: all pre-existing passing tests continued to pass.

**Insight 9: Learning an unfamiliar DSL/API by code reading and bytecode decompilation**
- *Capability:* The agent learned the FAMILIAR scripting language (FML) and its Java API entirely by reading source code, existing tests, and **decompiling JARs with `javap`** — not documentation. It correctly used `FM()`, `configs`, `counting`, `isValid`, `deads()`, `falseOptionalFeatures()`, `FeatureModelVariable`, `ConfigurationVariable`, and the Xtext grammar.
- *Evidence:* The agent used `javap` to reverse-engineer APIs from compiled JARs when source wasn't available. (Webfml.md, lines 4807-4815): `javap -classpath {} fr.familiar.variable.FeatureModelVariable` to discover `getAllConstraints()`. For ConfigurationVariable, it went through a 3-stage compile-driven learning loop: (1) abstract class error → (2) javap discovery of OpSelection → (3) factory method discovery via ConfigurationVariableFactory.
- *Transcript quote (Webfml.md, line 6631):* After a compile error on `OpSelection`, the agent ran javap and found `org.xtext.example.mydsl.fml.OpSelection` in the Xtext-generated package.
- *Quantification:* Correctly used 15+ FAMILIAR API methods, FML script syntax, and 4 different variable types. Used javap at least 3 times to discover undocumented APIs.

**Insight 10: Full-stack rewrite preserving behavioral semantics**
- *Capability:* Rewrote the entire webfml frontend+backend from Play/Scala/AngularJS to Spring Boot/React/TypeScript while preserving the original behavioral contract: FML console interpretation, variable display, feature model synthesis.
- *Evidence:* 19 commits, 20,260 insertions. The agent created proper REST APIs wrapping the FAMILIAR interpreter, managed HTTP sessions for per-user state, and implemented concurrent access safety.
- *Quantification:* Technology stack completely replaced (5 major frameworks). Original features preserved + 6 new features added.

**Insight 11: Thread-safety diagnosis in concurrent web context**
- *Capability:* Identified that the FAMILIAR interpreter (designed for single-user CLI use) was not thread-safe when exposed through a web server, causing random "not a feature model" errors under concurrent HTTP requests.
- *Evidence:* Commit 2be45f4c adds `synchronized(interpreter)` blocks around all eval calls. The agent reasoned about the web server's request threading model vs. the interpreter's single-threaded design.
- *Quantification:* 2 files changed, 22 lines added. Eliminated an entire class of intermittent runtime errors.

### Theme C: Research Ecosystem Lessons

**Insight 12: The "dead prototype" revival barrier is practical, not conceptual**
- *Capability demonstrated:* FAMILIAR's algorithms (FM merge, slice, analysis) are well-published and understood. The barrier to use was entirely practical: broken build, outdated dependencies, defunct web UI. A coding agent eliminated this barrier in ~4 days.
- *Evidence:* From "doesn't compile on any modern JDK" to "working web app with new features" in 34 commits across 3 repos.
- *Before/After contrast:* Before: zero users possible (build failure). After: anyone with Java 11+ and a browser can use FAMILIAR's full feature set plus new capabilities.

**Insight 13: Java ecosystem churn disproportionately affects research prototypes**
- *Capability demonstrated:* The agent dealt with a cascade of Java ecosystem changes: Java modules (9+), reflection restrictions (16+), javax→jakarta, Tycho build system overhauls, Eclipse target platform evolution, OSGi bundle resolution changes.
- *Evidence:* The `--add-opens java.base/java.lang.reflect=ALL-UNNAMED` flag hints that Java 17+ migration will require more invasive changes. FeatureIDE 2.7.5 (2015) uses reflection patterns that modern Java restricts.
- *Lesson:* Research tools depending on Eclipse/OSGi face steeper migration cliffs than those using simpler build systems.

**Insight 14: Test suites as migration safety nets (and their limits)**
- *Capability demonstrated:* The existing 958-test suite served as a crucial regression detector. The agent used test results to guide debloating decisions (e.g., TVL removal reduced errors, confirming safe removal).
- *Evidence:* Error trajectory: 151 (post-migration) → 98 (SAT4J fix) → 28 (TVL removal). Each step verified no new failures.
- *Limit:* Some debloating (e.g., removing S2T2toFML with 123K lines) was validated by code analysis + successful compilation, not test coverage. Trust depends on the existing test suite's completeness.

**Insight 15: "Strategic steering with tactical autonomy" — the interaction pattern**
- *Capability demonstrated:* The human-agent interaction follows a consistent pattern: the human provides goals and constraints ("make it run on Java 11", "debloat TVL", "same test results except TVL"), reviews plans, reports bugs, and occasionally provides domain corrections. The agent does all implementation, diagnostic reasoning, and iterative debugging autonomously. The human never writes or dictates code.
- *Evidence (from all transcripts):* 126 human prompts across 28,682 lines of transcript = 228 lines of agent work per human prompt. Prompt categories: 23 directives, 23 commit/push, 14 feature requests, 13 bug reports, 13 debloating, 7 questions, 4 positive feedback, 3 approvals. Only 3 prompts were simple "yes proceed" approvals.
- *Transcript pattern:* Human says "I'd like to configure a feature model" → agent designs REST API + frontend + SAT propagation → human reports a bug → agent diagnoses and fixes → human says "commit and push". This is closer to product-owner/contractor than pair programming.
- *MWE2 pragmatism (FAMILIAR cc migration.md, line 1614):* When MWE2 code generation failed on Java 11, the agent pivoted from fixing to working around: restoring pre-generated sources from git and disabling the generation phase entirely (`<phase>none</phase>`). This shows pragmatic engineering judgment.

**Insight 16: Coding agents as "beyond-restoration" accelerators**
- *Capability demonstrated:* The agent didn't just restore FAMILIAR to its 2015 state — it exceeded it. Features never implemented (SAT configuration, dead feature analysis, variant derivation, live SVG preview) were added during the migration.
- *Evidence:* Phase 6 commits add ~9,000 lines of new functionality. The template-based derivation engine and live configurator represent genuinely new research tool capabilities.
- *Quantification:* 6 new features in 2 days, on top of the 2-day migration+debloating effort. The agent's productivity on greenfield features was comparable to its productivity on migration tasks.

---

## Appendix: Key Transcript Evidence (with line numbers)

| Capability | File | Lines | Quote/Evidence |
|---|---|---|---|
| Progressive SAT4J diagnosis | FAMILIAR cc migration.md | 2853-3055 | Three-layer root cause: JAR→version→OSGi split-package |
| MWE2 pragmatic workaround | FAMILIAR cc migration.md | 1573-1636 | Pivoted from fix to workaround: restore xtend-gen, `<phase>none</phase>` |
| javap API discovery | Webfml.md | 4807-4821 | `javap -classpath {} fr.familiar.variable.FeatureModelVariable` |
| ConfigVariable compile-driven learning | Webfml.md | 6542-7198 | 3 rounds: abstract class error → javap → factory method |
| OR/XOR/MUTEX group handling | Webfml.md | 2198-2297 | Correct FeatureEdge.OR/MUTEX/MANDATORY/HIERARCHY mapping |
| Dead features + false optionals | Webfml.md | 7960-8045 | `fmv.deads()`, `fmv.falseOptionalFeatures()` with color coding |
| SAT configuration propagation | Webfml.md | 5954-6172 | OpSelection.SELECT/DESELECT, AutoConfMode.MAX/MIN/RANDOM |
| TVL impact prediction | FAMILIAR cc migration.md | 3385-3429 | Predicted "errors: 98→29" — matched actual results |
| Proactive debloating scan | FAMILIAR cc migration.md | 5482-5576 | `import.*gagawa → 0 files` across all JARs |
| mvn clean → xtend-gen recovery | FAMILIAR cc migration.md | 2920-2933 | Immediate git checkout of deleted generated files |
| BDD flakiness resilience | Webfml.md | 5535-5661 | Retry + exponential backoff + synchronized for native lib |
| Cross-repo dependency chain | ForeverseSynthesis.md | 2297-2314 | Identified missing GUI classes from FAMILIAR debloating |
| Thread-safety in web context | Webfml.md (commit 2be45f4c) | — | `synchronized(interpreter)` for FAMILIAR's non-thread-safe eval |
| Interaction pattern | All transcripts | — | 228 lines agent work per human prompt, "strategic steering" |
