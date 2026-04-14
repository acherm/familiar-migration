# Architecture Before/After — Draft v2

Same spatial layout in both figures, flat (LR), with split dependencies on the "before" side to show the variety.

## Before (2024): three repos, broken, tightly coupled

```mermaid
graph LR
    subgraph WEB1[" "]
        direction TB
        WEB_OLD["<b>webfml</b><br/>Play 2.x + AngularJS 1.x<br/><i>defunct</i>"]
    end

    subgraph KS1[" "]
        direction TB
        KSYNTH["<b>KSynthesis</b> (Scala)<br/>FM synthesis<br/>imports fr.familiar.gui"]
    end

    subgraph FAM1[" "]
        direction TB
        CORE["<b>familiar-language</b><br/>Java 6, Tycho 0.23<br/>Eclipse Mars / OSGi<br/>26 modules, 1069 Java files"]
        D1["TVL"]
        D2["S2T2/Lero"]
        D3["Pacogen"]
        D4["GUI/Prefuse"]
        D5["SAT4J 2.0"]
        D6["FeatureIDE 2.7.5"]
        D7["+ 23 more JARs"]
        CORE --- D1
        CORE --- D2
        CORE --- D3
        CORE --- D4
        CORE --- D5
        CORE --- D6
        CORE --- D7
    end

    WEB_OLD -.-> CORE
    KSYNTH -.-> CORE

    style WEB_OLD fill:#ff6b6b,color:#fff
    style CORE fill:#ffaa5e
    style D1 fill:#ffd6a5
    style D2 fill:#ffd6a5
    style D3 fill:#ffd6a5
    style D4 fill:#ffd6a5
    style D5 fill:#ffd6a5
    style D6 fill:#ffd6a5
    style D7 fill:#ffd6a5
```

**Status:** Build broken on JDK > 8. Web frontend defunct. Eclipse required. Many dependencies, several abandoned.

---

## After (Jan 2026): modernized, debloated, standalone, extended

```mermaid
graph LR
    subgraph WEB2[" "]
        direction TB
        WEB_NEW["<b>webfml</b><br/>Spring Boot 3 + React 18<br/>REST API, per-session state<br/><b>NEW:</b> FM viz, SAT config,<br/>analysis, derivation"]
    end

    subgraph KS2[" "]
        direction TB
        KSYNTH2["<b>KSynthesis</b> (Scala)<br/>FM synthesis<br/>aligned with debloated API"]
    end

    subgraph FAM2[" "]
        direction TB
        CORE2["<b>familiar-language</b><br/>Java 11, Tycho 4.0<br/>Eclipse 2023-03 / standalone JAR<br/>12 modules, 838 Java files"]
        DEPS_NEW["SAT4J 2.3.5 via FeatureIDE<br/>16 JARs (consistent versions)"]
        CORE2 --- DEPS_NEW
    end

    WEB_NEW -->|REST + JAR| CORE2
    KSYNTH2 -->|Maven dep| CORE2

    style WEB_NEW fill:#51cf66,color:#fff
    style CORE2 fill:#74c0fc,color:#fff
    style DEPS_NEW fill:#a5d8ff
    style KSYNTH2 fill:#a5d8ff
```

**Status:** Compiles on Java 11+, Apple Silicon supported. Modern web stack. New variability services (highlighted).

---

## What the figure conveys (replaces Section 3.3 prose)

The two diagrams keep **the same layout**: webfml top-left, KSynthesis middle-left, familiar-language right with its dependencies stacked underneath. This makes the before/after differences immediately visible:

- **Dependencies collapse:** 7+ items → 1 (consistent SAT4J via FeatureIDE)
- **Eclipse coupling removed:** OSGi plugins → standalone JAR
- **Web frontend revived:** defunct → modern stack with new services
- **KSynthesis aligned:** GUI dependency removed

## Compact list to keep in Section 3.3 (pointing to figure)

> The work proceeded through five phases: **(1) core migration** (Java 11, Tycho 4.0, SAT4J fix); **(2) systematic debloating** (TVL, S2T2, Pacogen, GUI/Prefuse, orphan modules); **(3) Eclipse decoupling** (standalone JAR + cross-project alignment with KSynthesis); **(4) web modernization** (Spring Boot 3 + React 18); **(5) variability evolution** (FM visualization, SAT-based configuration, anomaly detection, variant derivation). Figure~\ref{fig:archi} shows the resulting before/after architecture. Phases 1–4 are *migration*; phase 5 is *evolution*.
