# Focus, Logic & Peer-Review Audit (`reviews/audit-focus-and-logic.md`)

**Auditor:** Independent Verifier (`@verifier`)  
**Benchmark:** `DECISIONS.md` & `tools/Research-Paper-Writing-Skills/research-paper-writing/references/paper-review.md`

---

## 1. Construct Discipline (Anti-Drift Toward "Levels of Anxiety")

- **Status:** **PASS**
- **Evidence:** `check_citations.py` measured `117` factor/trigger/source terms vs. `5` occurrences of `anxiety level(s)` across Chapters 1 and 2.
- **Manual Inspection of All 5 Occurrences:**
  1. `01-introduction.md:11`: "...and overall interpreting anxiety levels or teacher interventions (Hoang & Ho, 2026; Tran, 2025)." *(Gap statement contrasting prior level-focused work)*
  2. `01-introduction.md:15`: "Rather than merely quantifying overall anxiety levels, the research seeks to identify, rank, and explain the concrete cognitive, procedural, personal, and classroom-contextual triggers..." *(Explicit scope exclusion)*
  3. `02-literature-review.md:37`: "...a critical methodological divide persists between research measuring *anxiety levels* and research investigating *anxiety-provoking factors*." *(Explicit paradigm contrast)*
  4. `02-literature-review.md:78` (Table 2.1): "Measures anxiety levels rather than causal taxonomy..." *(Limitation of Chiang, 2006, 2010)*
  5. `02-literature-review.md:108` (Table 2.2): "Measures overall anxiety level, not causal factor domains" *(Limitation of ICAS-44)*
- **Conclusion:** Zero construct drift. Every mention of anxiety levels explicitly contrasts the level-measurement tradition against the study's factor-based focus.

---

## 2. Cross-Chapter Coherence, Non-Duplication & RQ Alignment

| Dimension | Assessment | Evidence |
|---|---|---|
| **Ch1 <-> Ch2 Coherence** | **PASS** | Ch1 concisely establishes the HCMUE K49 context, cognitive/affective rationale, gap, 6-category taxonomy, 3 RQs, and significance without duplicating Ch2's deep theoretical or empirical synthesis. |
| **Ch2.1–2.3 <-> Ch2.4–2.6 Coherence** | **PASS** | Sections 2.1–2.3 establish psychological theories (Spielberger, Scovel, Lazarus & Folkman, Bandura, ACT, FLA), Gile's Effort Models/note-taking, and IA construct separation. Sections 2.4–2.6 pivot cleanly into the 6 factor domains, Vietnamese studies, framework comparison (Tables 2.1–2.2), Conceptual Framework (Figure 2.1), and 4 research gaps. |
| **RQ1–RQ3 Alignment Across Ch1, Ch2, Ch3** | **PASS** | **RQ1** (prominent factors) aligns with Ch2's 6-category taxonomy + Ch3's 5-point Likert questionnaire (expert-reviewed, piloted $\alpha \ge .70$, SPSS descriptives). **RQ2** (how/why factors provoke anxiety) aligns with Ch2's Gile + Appraisal/ACT mechanisms + Ch3's student interviews (*n* ≈ 8–12, Braun & Clarke, 2006). **RQ3** (lecturer perceptions & mitigation strategies) aligns with Ch2's Multi-Perspective Gap + Ch3's lecturer interviews (*n* ≈ 3–5, Braun & Clarke, 2006). |
| **Zero Placeholder Tokens** | **PASS** | `Placeholders found: 0` in Ch1 and Ch2. (`03-methodology-outline.md` is an intentional alignment stub per `DECISIONS.md`.) |

---

## 3. Adversarial Peer-Review Checklist (`paper-review.md`)

1. **Contribution:** **PASS** — Clearly articulates four interrelated gaps (construct/focus, methodological, contextual non-elite Vietnamese cohort, and multi-perspective lecturer triangulation).
2. **Writing Clarity & Flow:** **PASS** — Formal academic prose throughout; smooth transitions between 2.3->2.4 and 2.5->2.6; consistent terminology and table/figure numbering (`Table 2.1`, `Table 2.2`, `Figure 2.1`).
3. **Claim–Evidence Alignment:** **PASS** — Every major claim in Ch1 and Ch2 is backed by verified citations and exact sample/statistical details, with explicit methodological caveats for Ferdowsi & Razmi (2024), Tran (2025), Sabrina (2025), and Wang (2025).
4. **Method Design Soundness:** **PASS** — Explanatory sequential mixed-methods design (`QUAN -> qual`) in Ch3 outline directly addresses the qualitative-only limitation of Ferdowsi & Razmi (2024) and the small elite sample limitation of Hoang & Ho (2026).

**Minor Observation (Non-Blocking):** In `02-literature-review.md:139` (Figure 2.1 Mermaid node `M2`), the parenthetical citation list `(Lazarus & Folkman, 1984; Bandura, 1997; Spielberger, 1983; Horwitz et al., 1986)` is not alphabetized (unlike the corresponding running prose on line 124).

**Automated Check:** `python3 scripts/check_citations.py --strict` exited `0` (**PASS**).
