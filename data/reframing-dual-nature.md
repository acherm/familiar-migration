# The Dual Nature: Migration as a Test of Variability Understanding

## The Core Insight

FAMILIAR is not a software product line — it is a *tool for engineering SPLs*.
It manipulates feature models, computes dead features and false optionals, performs SAT-based configuration, synthesizes feature model hierarchies.
These are variability concepts that the coding agent must **master** in order to correctly implement the tool's functionality.

This makes the migration uniquely revealing.
Any software migration involves domain knowledge — migrating a banking app requires understanding transactions, migrating a compiler requires understanding ASTs.
But FAMILIAR's domain is *variability modeling*, which gives us a precise vocabulary and formal criteria to evaluate the agent's domain understanding.
We can check: does the agent know what a dead feature is?
Does it correctly distinguish OR-groups from XOR-groups?
Does it understand that false optionals arise from the interaction between tree hierarchy and cross-tree constraints?

To make the modernized web frontend (webfml) work, the agent **had to master these variability concepts**:

- To display a feature model → must understand tree hierarchies, mandatory/optional, OR/XOR/MUTEX groups
- To synthesize a feature model → must integrate KSynthesis and its ranking heuristics
- To configure a feature model → must implement SAT-based constraint propagation with select/deselect/unselect semantics
- To analyze a feature model → must compute dead features and false optionals
- To derive a product variant → must map a configuration (selected features) to concrete artifacts

**The migration is the forcing function for variability mastery.**
You can't successfully modernize a variability modeling tool without getting variability right.

This creates a unique experimental setup:
- **The SE question** (can the agent migrate a complex, decade-old legacy codebase?) and
- **The variability question** (can the agent master the concepts that the tool implements?)

...are answered by the **same experiment**.
The migration doesn't just *test* SE capabilities — it *requires* variability mastery as a necessary condition for the tool to function correctly.

## How This Changes the Paper Framing

### Current framing (weak)
"We migrated FAMILIAR and also found the agent could handle variability concepts."
→ Reads like: SE migration paper + bonus variability observations.

### Proposed framing (strong)
"Migrating a variability modeling tool is a uniquely revealing test of coding agent capabilities, because the agent must master variability concepts — feature models, dead features, configuration propagation, derivation — to make the tool work correctly."
→ Reads like: the choice of FAMILIAR is deliberate and methodologically significant.

### The argument chain

1. Research prototypes rot (general problem)
2. SPL tools rot especially hard (Java/Eclipse ecosystem churn)
3. We migrated FAMILIAR with a coding agent (practical contribution)
4. **But here's what makes FAMILIAR special as a case study:** FAMILIAR is a tool *for* variability modeling. To make the modernized tool actually work, the agent must master variability concepts:
   - Parse and visualize feature models with correct group semantics (OR vs. XOR vs. MUTEX)
   - Implement SAT-based configuration propagation (select/deselect with constraint enforcement)
   - Detect dead features and false optionals (concepts from FM analysis literature)
   - Design a variant derivation engine (mapping configurations to artifacts)
5. So the migration serves as a **dual evaluation**:
   - How well can agents handle complex legacy migration? (SE)
   - Can agents master the variability concepts that the tool implements? (Variability)
6. This dual nature connects to the GAI4SPL model: Level 3 requires "becoming an experienced user of existing PLE tools" — our migration is direct evidence.

## Title Candidates

The title should convey both dimensions — not just "migration" but "migration as a test of variability understanding."

**Option A (direct):**
> *Can Coding Agents Get Variability? Lessons from Migrating FAMILIAR*

Pro: provocative question, names the tool, implies both SE and variability. Con: might sound like a position paper.

**Option B (dual nature explicit):**
> *Migrating a Variability Tool as a Test of Coding Agent Capabilities*

Pro: clearly states the dual-evaluation methodology. Con: doesn't mention what was found.

**Option C (result-oriented):**
> *From Dead Code to Dead Features: Reviving a Variability Tool with Coding Agents*

Pro: "dead code" (SE/debloating) and "dead features" (variability concept) in the same title — captures the duality beautifully. Catchy. Con: might be too playful for LNCS.

**Option D (balanced):**
> *Reviving FAMILIAR with a Coding Agent: Migration as a Test of Variability Understanding*

Pro: names the tool, states the methodology, implies the finding. Con: long.

**Option E (minimal change):**
> *Migrating a Variability Modeling Tool with Coding Agents: A Dual Evaluation of SE and SPL Capabilities*

Pro: explicit about dual evaluation. Con: subtitle is heavy.

**Option F (compact + meaningful):**
> *When Migration Meets Variability: A Coding Agent Revives FAMILIAR*

Pro: compact, two themes in the title, names the tool. Con: slightly informal.

**Recommended: Option C or A.**

Option C (*From Dead Code to Dead Features*) is the most memorable and captures the dual nature in a single phrase:
- "Dead code" = the SE dimension (debloating 828K lines)
- "Dead features" = the variability dimension (detecting FM anomalies)
- The movement from one to the other IS the story

## Revised RQ Framing

### Current RQs
- RQ1: Can the agent handle variability concepts?
- RQ2: What SE capabilities does it demonstrate?
- RQ3: What interaction patterns emerge?

### Proposed revision (emphasizing the dual nature)

**RQ1 (The forcing function):**
*To what extent does migrating a variability tool force a coding agent to demonstrate domain-specific SPL understanding — and does it get it right?*

This RQ captures the key insight: the migration isn't *about* variability, but variability understanding *emerges from* the migration. The answer reveals both SE capabilities (it can migrate) and SPL capabilities (it can operationalize variability concepts).

**RQ2 (SE capabilities — what makes this migration hard):**
*What software engineering challenges arise when migrating a decade-old, multi-project research prototype, and how does the agent handle them?*

Same as before but framed as "what makes this hard" rather than "what capabilities does it show."

**RQ3 (Implications — what this means for research tools and the GAI4SPL roadmap):**
*What does this experience reveal about the feasibility of agent-assisted modernization of research tool ecosystems, and where does it fall on the GAI4SPL automation scale?*

This RQ now connects to the GAI4SPL model directly, making the paper contribute to an existing research conversation rather than standing alone.

## The "Final Demonstration" Angle

The user mentions a "final demonstration" — the idea that the end state (FAMILIAR running with new features) is itself evidence of SPL understanding. This could be structured as:

**Before → After as evidence:**

| To make this work... | ...the agent had to master this concept | Evidence of mastery |
|------------|-----------------|------------------------|
| FM tree display | Mandatory/optional, OR/XOR/MUTEX group semantics | Correct `FeatureEdge` mapping (after 3 iterations) |
| FM analysis | Dead features, false optionals, validity | Correct `deads()`, `falseOptionalFeatures()`, `isValid()` usage |
| Configuration | SAT-based constraint propagation, select/deselect semantics | 475-line `ConfigurationService` with `OpSelection` |
| Derivation | Product derivation = mapping configuration to artifacts | 386-line template engine from scratch |
| Synthesis | Interactive FM synthesis with ranking heuristics | KSynthesis/Scala integration, thread-safety fix |

**Every row in this table is a variability concept the agent had to master.** Not because we asked it to demonstrate variability knowledge, but because the tool doesn't work without it. The migration *forced* the mastery and *produced* the evidence.

## Connection to GAI4SPL

The dual-nature argument strengthens the GAI4SPL positioning:

- Level 2 describes variability-aware but limited support. Our agent exceeds this.
- Level 3 states: *"this level might only be achieved if the GAI becomes an experienced user of existing PLE tools."*
- **Our migration forced the agent to become an experienced user of FAMILIAR** — learning its API via `javap`, mastering its variability concepts through implementing them, integrating its reasoning backends. Migration = forced learning = Level 3.

This is a stronger argument than "the agent can handle variability" — it's "**the migration of a variability tool is the mechanism by which the agent is forced to master variability concepts, and we can precisely evaluate whether it succeeded.**"
