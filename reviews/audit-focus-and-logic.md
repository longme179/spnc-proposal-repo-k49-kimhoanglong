# Adversarial Peer-Review, Scope, Focus & Logic Audit (`reviews/audit-focus-and-logic.md`)

**Auditor:** Independent Verifier & Adversarial Peer-Review Auditor (`@auditor-v2`)  
**Benchmarks:** `DECISIONS.md` & `tools/Research-Paper-Writing-Skills/research-paper-writing/` (`SKILL.md`, `references/paper-review.md`, `references/does-my-writing-flow-source.md`)  
**Final Verdict:** **PASS** (**0 Critical**, **0 Moderate** defects remaining after Round 2 verification; 2 non-blocking minor stylistic notes logged in Section 6)

---

## 1. Strict Deliverable Scope Verification

- **Locked Scope (`DECISIONS.md`):** **ONLY** Chapter 1 (Introduction), Chapter 2 (Literature Review), and APA 7th References list (**NO** Abstract, **NO** Methodology chapter/stub, **NO** Expected Outcomes, **NO** Proposed Timeline, **NO** Appendices).
- **`manuscript/` Directory Inventory Check:**
  - `manuscript/01-introduction.md` — Chapter 1: Introduction (1,215 words) — **IN SCOPE**
  - `manuscript/02-literature-review.md` — Canonical merged Chapter 2: Literature Review (7,192 words) — **IN SCOPE**
  - `manuscript/06-references.md` — APA 7th References list (78 verified entries) — **IN SCOPE**
  - `manuscript/02a-litrev-foundations.md` & `manuscript/02b-litrev-factors.md` — Intermediate parallel-authoring Chapter 2 split drafts (both strictly Chapter 2 content; superseded by canonical `manuscript/02-literature-review.md`). *Packaging Note:* Exclude `02a`/`02b` (or archive them) when assembling the final root `main.md` / `main.docx` deliverable.
- **Forbidden Section Check:** **0** Abstract files/sections, **0** Methodology chapters/stubs (`03-methodology-outline.md` confirmed absent; `01-introduction.md` Section 1.3 contains strictly conceptual RQ progression with zero SPSS/sampling/coding or `Braun & Clarke, 2006` creep), **0** Expected Outcomes, **0** Proposed Timeline, **0** Appendices. **STATUS: PASS.**

---

## 2. Construct Discipline (Anti-Drift Audit)

- **Central Construct:** *Anxiety-provoking factors* (causes, triggers, sources, and classroom stressors in consecutive interpreting), NOT "levels of anxiety".
- **Automated Ratio (`check_citations.py`):** **124** factor/trigger/source/stressor occurrences vs. **3** occurrences of `anxiety level(s)` / `levels of anxiety` (ratio **41.3 : 1**).
- **Manual Audit of Every Single `anxiety level(s)` Occurrence:**
  1. `manuscript/01-introduction.md:11`: *"...and general anxiety levels alongside teacher support (Tran, 2025). However, no study has systematically identified and explained the full spectrum of CI anxiety-provoking factors..."* — **Strictly contrastive gap statement.**
  2. `manuscript/01-introduction.md:15`: *"Moving beyond quantifying aggregate anxiety levels, this investigation isolates the concrete personal, input, procedural, social, output, and instructional triggers..."* — **Explicit scope exclusion.**
  3. `manuscript/02-literature-review.md:47`: *"...a decisive diagnostic divide separates research measuring anxiety levels from research identifying anxiety-provoking factors."* — **Explicit paradigm contrast anchoring the pivot from Section 2.3 to Section 2.4.**
- **Conclusion:** **Zero construct drift.** Foundational severity instruments (FLCAS, ICAS-44, IAS, ICFLA) are evaluated solely to establish IA as an autonomous construct, contrast the level tradition against the factor tradition, and justify Ferdowsi and Razmi's (2024) six-category conceptual taxonomy. **STATUS: PASS.**

---

## 3. Paragraph Clarity, Flow, Coherence & Mechanics Audit

| Audit Criterion | Status | Evidence & Assessment |
|---|---|---|
| **One Message per Paragraph & Topic-Sentence First** | **PASS** | Reverse-outlining all 11 paragraphs of Ch. 1 and all 40 prose paragraphs of Ch. 2 confirms every paragraph opens with a self-contained claim-bearing topic sentence mapped directly to its subsection thesis (zero multi-topic sprawl). |
| **Section 2.3 -> Section 2.4 Transition** | **PASS** | Section 2.3 closes (`02-literature-review.md:47`) by diagnosing the pedagogical bluntness of global severity scores and explicitly launching the factor tradition; Section 2.4 opens (`02-literature-review.md:51`) directly on that pivot ("Shifting from global severity measurement to diagnostic trigger analysis..."), creating a seamless logical bridge. |
| **Ch. 1 <-> Ch. 2 Internal Consistency** | **PASS** | Locked RQ1–RQ3 wording in `01-introduction.md:23–25` matches `DECISIONS.md:18–20` verbatim and maps 1:1 onto Section 2.6's four research gaps (`02-literature-review.md:199–206`) and Figure 2.1 (`RQ1–RQ3`). Round 1 internal contradictions (`Chiang, 2006` vs. `2010`; `Dong et al., 2013` UG-only sample) are 100% resolved. |
| **Self-Contained Nouns & Terminology Stability** | **PASS** | Core constructs (`CI`, `IA`, `FLA`, `ISE`, `STM`, `ACT`, `GSR`, `IASM`, `FLCAS`, `ICAS-44`, `ICFLA`, `IAS`, `STAQ`, `ILA`) are defined cleanly before reuse; all 30+ abbreviations in Tables 2.1 and 2.2 are defined alphabetically in APA 7th `*Note.*` captions (`02-literature-review.md:117, 148`). |
| **Zero Raw LaTeX & Zero Placeholders** | **PASS** | `0` raw LaTeX expressions (`$...$`, `\alpha`, `\ge`) and `0` placeholder tokens (`[TODO]`, `[TBD]`, `???`) across `01-introduction.md`, `02-literature-review.md`, and `06-references.md`. |
| **Visual Presentation (Tables 2.1–2.2 & Figure 2.1)** | **PASS** | Both Markdown tables use clean minimal-ink columns with APA 7th titles and notes; Figure 2.1 uses valid `flowchart LR` Mermaid syntax with quoted node labels, accurate 6-domain-to-mechanism causal routing, and alphabetized citations. |

---

## 4. Five-Dimension Adversarial Self-Review (`paper-review.md`)

Applying the five rejection-risk dimensions from `tools/Research-Paper-Writing-Skills/research-paper-writing/references/paper-review.md` (calibrated to a Chapters 1–2 Research Proposal without an experimental results/methodology chapter):

| Dimension (`paper-review.md`) | Skeptical Reviewer Probe | Manuscript Evidence | Verdict |
|---|---|---|---|
| **1. Contribution** | *Is this merely another generic "students feel anxious in interpreting" replication?* | Articulates four non-overlapping gaps (`02-literature-review.md:201–204`): (a) shifting from aggregate severity scales to six-domain causal triggers; (b) bridging qualitative taxonomy listing with quantitative prominence ranking and mechanism explanation; (c) studying representative third-year HCMUE English–Vietnamese trainees rather than elite top-10% cohorts (`Hoang & Ho, 2026`); and (d) adding CI lecturer diagnostic perceptions and mitigation strategies absent across prior literature. | **PASS** |
| **2. Writing Clarity** | *Does each paragraph carry one clear message with stable terms and smooth section transitions?* | Verified via reverse outline across Ch. 1 (`1.1`–`1.4`) and Ch. 2 (`2.1`–`2.6`). Backward-then-forward problem framing in Ch. 1 flows cleanly into Ch. 2's theory -> CI mechanics -> IA autonomy -> 6-domain + Vietnam synthesis -> 9-framework evaluation -> integrated model (Figure 2.1) -> 4 gaps. All table abbreviations are self-contained via APA 7th `*Note.*` entries. | **PASS** |
| **3. Empirical / Evidence Strength** | *Are claims backed by rigorous, recent, cross-linguistic evidence rather than cherry-picked or weak venues?* | Anchored in **78 verified sources** spanning 1956–2026 (including 2025–2026 high-impact venues: *Target*, *Acta Psychologica*, *Psychological Research*, *Humanities and Social Sciences Communications*, *International Journal of Applied Linguistics*, *Japanese Psychological Research*, *Poznań Studies in Contemporary Linguistics*). Weak or flawed sources (`Ferdowsi & Razmi, 2024`; `Tran, 2025`; `Sabrina, 2025`; `Wang, 2025`) are transparently bounded with explicit methodological caveats rather than over-claimed. | **PASS** |
| **4. Evaluation / Literature Coverage Completeness** | *Are counter-evidence, boundary conditions, and competing models fairly evaluated rather than straw-manned?* | Explicitly incorporates null and nuanced findings: `Korpal & Mellinger (2025)` (regional intranational US accent did not independently elevate stress, unlike task onset), `Hoang & Ho (2026)` (null regression *p* = .916 explained via elite top-10% range restriction and low-stakes exams), `Jiang & Lv (2026)` (compensatory mobilization at peak syntactic complexity), and `Li & Zhu (2026)` (preserved lexical/syntactic complexity alongside disfluency trade-offs). Evaluates **9** frameworks fairly in Section 2.5.1 and Table 2.2 (FLCAS, ICFLA, ICAS-44, Kang 2010, IAS, STAQ, IASM, Consecutive ILA, Ferdowsi & Razmi 2024). | **PASS** |
| **5. Conceptual / Design Soundness** | *Does adopting Ferdowsi & Razmi (2024) introduce fatal bias given its editorial Table 1 error, and does the conceptual framework match RQ1–RQ3?* | Explicitly restricts adoption to the **conceptual six-category taxonomy ONLY**, rejecting its flawed qualitative frequency ranking (`02-literature-review.md:154`). Resolves the taxonomy's descriptive limitation by anchoring it in two validated explanatory pillars (`Gile, 1995, 2009` cognitive capacity + `Spielberger, 1966, 1983`; `Lazarus & Folkman, 1984`; `Bandura, 1986, 1997`; `Horwitz et al., 1986`; `Eysenck et al., 2007`; `Song et al., 2026` appraisal & attentional control) mapped transparently to RQ1–RQ3 (Figure 2.1). | **PASS** |

---

## 5. Claim–Evidence Alignment Map (`Research-Paper-Writing-Skills`)

| Major Claim (Ch. 1 & Ch. 2) | Supporting Evidence Cited in Manuscript | Status |
|---|---|---|
| **Claim 1:** Novice CI trainees operate near cognitive saturation across Phase 1 and Phase 2, making minor problem triggers destabilizing (`01-introduction.md:7`; `02-literature-review.md:23–31`). | `Gile (1995, 2009)`; `Arumí Ribas (2012)`; `Chen (2016, 2017)`; `Wang et al. (2026)` (*N* = 30, 80/140/200s non-linear decoding drop); Vietnamese bottlenecks (`Dang & Do, 2025`; `Do & Le, 2026`; `Phuong et al., 2023`). | **Supported** |
| **Claim 2:** Interpreting anxiety is empirically distinct from general trait anxiety and classroom FLA, predicting CI impairment independently (`01-introduction.md:9`; `02-literature-review.md:37–41`). | `Chiang (2006, 2009, 2010)` (*N* = 327; *N* = 213); `Dong et al. (2013)` (*N* = 245, α = .92, 56% unique variance, predictive *r* = −.434 / −.417 / −.269); `Yan & Liang (2022)` (*r* = −.29, *p* = .04); `Liu & Zhang (2023)`; `Xing (2025)` (*r* = −.708). | **Supported** |
| **Claim 3:** Subjective cognitive appraisal and self-reported IA drive executive attentional disruption and disfluency more consistently than autonomic arousal alone (`01-introduction.md:9, 31`; `02-literature-review.md:11, 45, 159`). | `Lazarus & Folkman (1984)`; `Bandura (1986, 1997)`; `Eysenck et al. (2007)`; `Song et al. (2026)` (*N* = 44 eye-tracking + GSR); `Kumcu & Duman (2026)` (*N* = 20 multimodal); `Li & Zhu (2026)` (*N* = 42 ACT trade-off); `Zhao (2022)`; `Zhao et al. (2023)`. | **Supported** |
| **Claim 4:** Six converging classroom trigger domains—Individual, Input, Note-taking, Output, Environmental/Peer, and Teacher—explain CI distress across Phases 1–2 (`01-introduction.md:17`; `02-literature-review.md:51–88`). | Synthesized across 2.4.1–2.4.6 with converging cross-linguistic evidence (`Ferdowsi & Razmi, 2024`; `Walczyński, 2021`; `Xiao, 2025`; `Jiang & Lv, 2026`; `Wang et al., 2026`; `Zhao & Lin, 2025`; `Rojo López et al., 2021`; `Ghorbani Payborj & Ferdowsi, 2025`; `Chang, 2016`; `Huh, 2016`; `Liu, 2024`; `Zhu & Ruan, 2020`). | **Supported** |
| **Claim 5:** No single prior instrument captures all six classroom-actionable CI trigger categories without adaptation (`01-introduction.md:11`; `02-literature-review.md:125–152`, Table 2.2). | Direct 9-framework comparative audit (Table 2.2): FLCAS/ICFLA/IAS/STAQ omit note-taking; ICFLA/IAS/Hoang & Ho ILA omit teacher evaluation; IASM collapses note-taking & merges peers/teachers/environment; ICAS-44 scores aggregate severity. | **Supported** |
| **Claim 6:** Vietnamese CI anxiety research has not ranked all six trigger domains for representative third-year trainees or triangulated lecturer perspectives (`01-introduction.md:11`; `02-literature-review.md:91–95, 203–204`). | Exhaustive Vietnamese corpus review (`Hoang & Ho, 2026` elite top-10% *N* = 38, *p* = .916, omits input/peer/teacher; `Phuong et al., 2023` & `Do & Le, 2026` note-taking only; `Dang & Do, 2025` *N* = 8 STM pilot; `Tran & Do, 2022` rubrics; `Huynh & Nguyen, 2019` flipped classroom; `Tran, 2025` IJRISS rapid-review caveat). | **Supported** |
| **Claim 7:** Instructor scaffolding and learner metacognitive awareness offer actionable pathways to mitigate novice CI anxiety (`01-introduction.md:33–35`; `02-literature-review.md:87`). | `Setton & Dawrant (2016)`; `Liu (2024)` (*N* = 90 tech practice); `Zhu & Ruan (2020)` (*N* = 51 relaxation); `Wang (2025)` (reflective journaling, with IAS caveat); `Bontempo & Napier (2011)`; `Kao & Craigie (2013)` (*N* = 186); `Tran & Do (2022)`. | **Supported** |

---

## 6. Non-Blocking Minor Observations (0 Critical, 0 Moderate)

1. **Acronym expansion nuance (`01-introduction.md:9` vs. `02-literature-review.md:13, 17`):** Chapter 1 L9 expands `FLA` as "Foreign Language Classroom Anxiety", whereas Chapter 2 L13 expands `FLA` as "Foreign Language Anxiety" and L17 uses `FLCA` for "Foreign Language Classroom Anxiety" (matching Dewaele & MacIntyre, 2014). Both are standard in SLA literature; harmonizing Ch. 1 L9 to "Foreign Language Anxiety (FLA)" during final copyediting is optional.
2. **Pre-merge split files in `manuscript/`:** `manuscript/02a-litrev-foundations.md` and `manuscript/02b-litrev-factors.md` remain alongside canonical `manuscript/02-literature-review.md`; ensure the final build script compiles solely `01-introduction.md`, `02-literature-review.md`, and `06-references.md` into root `main.md` and `main.docx`.
