# Limitations and Subtle Errors

> An honest account of what went wrong, what the agent got subtly wrong,
> and what remains fragile. Organized by severity and type.

---

## 1. Feature Model Visualization: Three Iterations to Get It Right

The FM tree visualization required **three rounds of human correction** before working correctly.
This is the clearest example of the agent producing plausible-but-wrong code.

### Round 1: Missing children entirely

**Human (Webfml.md, line 2774):**
```
> it does not work perfectly... for fm1 = FM (A : B [C];)
> {"root":"A","tree":{"optional":[],"mandatory":[]}} which is not correct
> (C should be child optional, B should be child mandatory)
```

The agent's first implementation of `buildFeatureTree()` failed to traverse the FeatureIDE graph correctly — it returned empty child lists. The bug: using `getSource()/getTarget()` on edges without understanding that FeatureIDE's `FeatureGraph` has a non-obvious convention where hierarchy edges go from child to parent, not parent to child.

### Round 2: Group edges crash

**Human (line 3012):**
```
> for A: C B [D]; D: E [F]; F: (H|G); I got the error message
> {"msgError":"Edge must be a hierarchy edge, use getSources(e) instead!"}
```

The agent used `getSource(edge)` on OR/MUTEX group edges, but FeatureIDE's API requires `getSources(edge)` (plural) for group edges because they are hyperedges connecting one parent to multiple children simultaneously. This is an API subtlety — group edges in FeatureIDE are not binary edges.

### Round 3: Groups merged + missing MUTEX

**Human (line 3878):**
```
> two things to fix: when there are several xor-groups for a given feature,
> don't group them together... make them distinct. Furthermore, there is the
> notion of mutex group (like xor-group, but with a cardinality 0..1).
> Please adapt notation and fix
```

The agent had lumped all XOR-group children into a single group instead of tracking separate groups per edge. It also had no concept of MUTEX groups (0..1 cardinality) — a less common variability notation that the human had to explain.

### Takeaway

The agent eventually produced correct code, but the FM tree traversal required **domain expertise from the human** to identify what was wrong. The agent couldn't test this visually — it relied on the human looking at the rendered tree and spotting semantic errors. This is a limitation of text-based agents: they can't "see" visual output. Each fix was correct once the problem was identified, but the agent couldn't self-diagnose these issues.

---

## 2. False Optionals: Silent Failures and Inherited Technical Debt

### The subtle bug: BDD-dependent computation can silently return empty

The `falseOptionalFeatures()` implementation in FAMILIAR depends on BDD-based clique computation:

```java
// FeatureModelVariable.java (FAMILIAR core, line 1148-1168)
public Set<String> falseOptionalFeatures() {
    Set<String> r = new HashSet<String>();
    // This call depends on BDD library — the SAME library that's flaky!
    Collection<Set<String>> cliques =
        CliquesOperationFactory.mkCliques(this, _cliquesHierarchyComputation);
    if (cliques.size() == 0)
        return r;  // ← Returns EMPTY if BDD fails!
    // ... analysis using cliques ...
}
```

The webfml wrapper catches exceptions:
```java
// FamiliarInterpreterService.java (webfml)
try {
    Set<String> fo = fmv.falseOptionalFeatures();
    // ...
} catch (Exception e) {
    log.warn("Error getting false optionals: {}", e.getMessage());
    // Returns empty list — user sees "no false optionals" instead of an error
}
```

**The problem:** If the BDD library has a flaky failure (the same `ArrayIndexOutOfBoundsException` that plagues KSynthesis), the clique computation returns an empty collection, and `falseOptionalFeatures()` returns an empty set — **without throwing an exception**. The web UI then shows "no false optionals" when there might actually be some. The user has no way to know the computation failed silently.

### FAMILIAR's own FIXME comments

The FAMILIAR source code itself contains warnings about this method:

```java
// FeatureModelVariable.java, line 1172-1182
/**
 * FIXME: wrong (here: core features, but should be calculated using cliques)
 *
 * good one: A feature is false optional if it is modeled as optional while
 * actually being involved in (1) a mandatory one (real sense of fullMandatory)
 * or (2) being in a non ambiguous Mutex/Xor/Or group
 * TODO: I think we have to make the distinction
 */
public Set<String> fullMandatoryFeatures() {
    return falseOptionalFeatures(); // ← delegates to same potentially buggy method
}
```

The original developers (the paper's first author!) left TODO/FIXME comments noting that the distinction between "false optional" and "full mandatory" was not properly handled. The agent inherited this technical debt without knowing about it.

### Takeaway

The agent correctly called the API (`fmv.falseOptionalFeatures()`), wrote reasonable error handling, and produced correct test cases for simple FMs. But it couldn't know about:
1. The silent failure mode (BDD returns empty → false negatives)
2. The conceptual ambiguity in the underlying implementation (author's own FIXME)
3. The dependency on a flaky native BDD library for a critical analysis operation

**This is a fundamental limitation:** the agent trusts the API it finds. When the API itself is subtly buggy or has known issues documented only in code comments, the agent inherits those problems. It can't evaluate whether `falseOptionalFeatures()` produces correct results for complex FMs — it can only verify that the API call doesn't crash.

---

## 3. KSynthesis and BDD Flakiness: Resilience Over Correctness

The BDD library (`net.sf.javabdd`) caused intermittent `ArrayIndexOutOfBoundsException` errors during FM synthesis and analysis operations. The agent's fix was pragmatic:

```java
// KSynthesisService.java — retry with exponential backoff
for (int attempt = 1; attempt <= 5; attempt++) {
    try {
        synthesizer = new InteractiveFMSynthesizer(fmv, ...);
        break;
    } catch (ArrayIndexOutOfBoundsException e) {
        log.warn("BDD library error on attempt {}/5", attempt);
        Thread.sleep(150 * attempt);
    }
}
```

**Limitation:** This is a workaround, not a fix. The root cause (BDD library concurrency issue or internal state corruption) is never addressed. The retry approach means:
- Results may differ between runs (non-determinism)
- After 5 failures, the operation fails — no graceful degradation
- The silent failure mode in `falseOptionalFeatures()` (see above) means BDD flakiness can cause false negatives without any error being reported

The agent explicitly acknowledged this in the transcript (line 5535):
> *"That makes sense — the BDD library has a race condition or stateful issue. Let me add retry logic to handle this flakiness."*

It chose **resilience** over **correctness** — a reasonable engineering judgment, but one that should be documented.

---

## 4. Thread-Safety: Correct Fix, But After the Bug

The FAMILIAR interpreter was designed for single-user CLI use. When exposed via Spring Boot's multi-threaded request handling, concurrent requests corrupted interpreter state, causing random "not a feature model" errors.

**The sequence (Webfml.md, lines 5206-5860):**
1. Human reports: `"Error: fm2 is not a feature model... randomly I have this kind of error"` (line 5727)
2. Agent adds retry logic (commit 52a7777) — doesn't fix root cause
3. Agent adds more retries + sync lock (commit 617e0ff) — still doesn't fix it
4. **Finally** diagnoses the thread-safety issue and adds `synchronized(interpreter)` (commit 2be45f4)

**Limitation:** The agent needed **three attempts** and a human reporting persistent failures before correctly diagnosing the root cause as a thread-safety issue. The first two attempts (retry logic) treated the symptom, not the cause. This suggests the agent's first instinct for intermittent errors is resilience (retry), not root-cause analysis (concurrency).

---

## 5. Web UI Bugs: Visual Feedback Loop Missing

Several UI bugs required the human to act as the agent's "eyes":

| Bug | Lines | Issue | Root cause |
|-----|-------|-------|------------|
| Monaco editor tab content | 14390 | Wrong file shown when switching tabs | React state management bug |
| Project not appearing after add | 14634 | New project not in workspace list | Missing `onProjectAdded` callback |
| Robot SVG not rendering | 15194 | SVG variant not displayed in preview | External file reference not resolved |
| Template errors hidden | 14390 | Derivation errors not shown | Frontend not displaying error response |
| File loading fails | 13782 | Click on file → "Failed to load" | Path construction error (extra `source/` prefix) |

**Pattern:** All of these are frontend bugs that the agent couldn't detect because it doesn't render the web page. It reads the code and can reason about it, but can't visually verify that "clicking on Tab 2 shows Tab 1's content." The human is the visual oracle.

**Takeaway:** For full-stack web development, the agent is strong on backend logic and API design, but weaker on frontend state management and visual behavior. Every UI bug required human testing → error report → agent fix.

---

## 6. Configuration Format: Over-Generalized Then Over-Corrected

The configs display formatting went through **6 rounds of correction** (Webfml.md, lines 9168-10154):

1. Agent implements generic formatting for all variable types
2. Human: `"your implementation is simple but too general... I want this notation specifically for configs"`
3. Agent makes it config-specific
4. Human: `"what if strings have value {{ ahh }}?"` → tests edge case
5. Human: `"what if string value is '};{' ?"` → another edge case
6. Agent acknowledges: `"in very exceptional cases, it might not be suited"`

**Limitation:** The agent's first instinct was to apply a generic formatting rule to all types. When corrected, it over-fitted to the specific case. The human had to probe edge cases explicitly — the agent didn't volunteer them. This suggests that for domain-specific formatting/rendering, the agent needs human guidance to define the scope properly.

---

## 7. Compilation as the Only Test

Throughout the FAMILIAR migration, the primary verification method was:
1. `mvn clean install -DskipTests` (does it compile?)
2. `mvn integration-test` (do tests pass?)

The agent relied heavily on compilation success as a correctness signal. For debloating, this worked well — removing a module and verifying the build still succeeds is a strong signal. But for semantic correctness (does `falseOptionalFeatures()` return the right set? does the tree visualization show the correct groups?), compilation tells you nothing.

**The agent's testing approach in webfml:**
```java
// FamiliarControllerTest.java — test for false optionals
@Test
void testAnalyze_falseOptional() {
    // FM(A: B [C]; B -> C;) → C is false optional
    mockMvc.perform(get("/api/familiar/fm/fmFalseOpt/analyze"))
        .andExpect(jsonPath("$.falseOptionals", hasItem("C")));
}
```

This test is correct for this specific FM, but doesn't test edge cases:
- What about FMs with multiple false optionals?
- What about FMs where the BDD computation is needed (more than 2 features)?
- What about the interaction between false optionals and dead features?

The agent wrote tests for the happy path, not the edge cases. The human didn't ask for edge-case testing of the analysis operations.

---

## 8. Variability Concept Understanding: Correct but Not Deep

We initially suspected that the agent had made conceptual errors with false optionals — the kind of subtle mistake that would reveal surface-level understanding. Upon careful investigation, **the agent's test cases are all correct**: every assertion matches FAMILIAR's actual runtime behavior (verified by running the CLI). This was a surprise.

### What the agent got right (conceptually)

1. **Dead feature ≠ invalid FM.** The dead feature test asserts `isValid=true` alongside `deadFeatures.contains("B")`. Many SPL students confuse dead features with invalid FMs. The agent correctly captures that `FM(A: [B] [C]; B->C; C->!B;)` is valid (configs: `{A}`, `{A,C}`) despite B being dead. The reasoning in the comment is also correct: *"B is dead because it requires C, but C excludes B."*

2. **False optional = forced by constraints despite optional hierarchy.** The test `FM(A: B [C]; B->C;)` correctly identifies C as false optional: B is mandatory, B requires C, so C is always required despite the `[C]` notation. Verified against FAMILIAR CLI: `falseOptionals fm1` returns `{C}`.

3. **Invalid FM = unsatisfiable.** `FM(A: B; B->C; !C;)` correctly identified as contradiction.

### The real limitation: coverage, not correctness

The issue is not that the agent gets concepts *wrong*, but that it doesn't probe *deep enough*:

1. **No negative cases.** The agent never tests `FM(A: [B] [C]; B->C;)` — where B is *optional* and C is therefore **NOT** false optional. We verified with FAMILIAR: `falseOptionals` returns `{}`. The agent's test only covers the positive case. It doesn't demonstrate understanding of *why* the mandatoriness of B matters — the transitive chain from root through mandatory features to the constrained optional.

2. **No OR/XOR group edge cases.** The Benavides example `FM(A: B C; C: (D|E)+; B->D;)` — D is false optional within an OR-group — is never tested (verified: FAMILIAR returns `{D}`). FAMILIAR's own test suite (`FMLCleanupTest.testBenavides1`) covers this.

3. **No combined anomalies.** Dead features + false optionals in the same FM are tested in isolation, never together.

4. **Existing test suite not mined.** FAMILIAR's `FMLCleanupTest` contained richer examples that the agent had access to but didn't replicate for the webfml tests.

### Definitional understanding vs. operational fluency

The agent passes what we might call the "exam question" test: given a concept name, it writes a correct example and a correct assertion. But it doesn't pass the "tricky homework" test: probing boundary cases where the definition interacts with other concepts (groups, transitive constraints, combined anomalies).

This is a *different* limitation than getting things wrong. The agent is like a student who scores well on definitions but doesn't yet have the intuition that comes from years of working with feature models. For the paper, this distinction matters: the agent is **trustworthy on simple cases** but should not be trusted to design comprehensive test suites for domain-specific operations without expert review.

Notably, the agent's assertion message `"Valid FM should have no dead features"` — true for that specific FM — superficially contradicts the general principle demonstrated by its own dead feature test (valid FM *can* have dead features). The message is sloppy rather than wrong, but it suggests the agent composes assertions locally without cross-checking consistency across tests.

---

## Summary: Limitation Categories

| Category | Count | Description |
|----------|-------|-------------|
| **Visual/UI bugs** | 5 | Agent can't render web pages; human is the visual oracle |
| **API misunderstanding** | 3 | FeatureIDE graph API required 3 iterations for FM trees |
| **Inherited tech debt** | 2 | BDD flakiness + FIXME in falseOptionalFeatures() |
| **Symptom-first diagnosis** | 1 | Thread-safety: 3 attempts before root cause |
| **Over-generalization** | 1 | Config formatting: generic → too specific → edge cases |
| **Silent failures** | 1 | BDD failure → empty set → no error shown to user |
| **Correct but shallow domain tests** | 1 | Right assertions, but no negative/boundary cases for variability concepts |

### The meta-limitation

The agent operates in a **text-only feedback loop**: it reads code, runs commands, reads output. It cannot:
- See rendered web pages (visual testing is impossible)
- Know about upstream bugs in APIs it calls (inherited debt)
- Volunteer edge cases for domain-specific operations (needs human probing)
- Distinguish "empty result" from "computation failed silently"

These limitations don't invalidate the migration — the result works, and the variability-specific code is *correct* on all cases we tested. But they mean **human domain expertise remains essential** for:
1. Visual verification of frontend behavior
2. Comprehensive test design for domain-specific operations (the agent writes correct but shallow tests)
3. Edge-case identification that requires operational fluency with variability concepts
4. Cross-project context that spans multiple agent sessions
5. Detecting silent failures in inherited APIs
