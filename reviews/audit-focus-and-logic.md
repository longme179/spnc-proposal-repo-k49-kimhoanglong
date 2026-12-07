# Humanizer, Scope, Focus & Logic Audit (`reviews/audit-focus-and-logic.md`)

**Auditor:** Independent Verification & Local-File Parity Auditor (`@local-auditor`)  
**Scope:** `manuscript/01-introduction.md`, `manuscript/02-literature-review.md`, `manuscript/06-references.md`, `tools/humanizer/SKILL.md` (`blader/humanizer` v4.0.0)  
**Final Verdict:** **PASS** (**0 Critical**, **0 Moderate**, **0 Minor** defects remaining after Round 2 verification)

---

## 1. Strict Deliverable Scope Verification

- **Locked Scope:** **ONLY** Chapter 1 (`Introduction`: Sections 1.1–1.4), Chapter 2 (`Literature Review`: Sections 2.1–2.6, Tables 2.1–2.2, Figure 2.1), and APA 7th `References` (75 local-file-backed entries).
- **Heading Inventory Audit:**
  - `manuscript/01-introduction.md`: `# Chapter 1: Introduction` -> `1.1 Background of the Study`, `1.2 Aim of the Research`, `1.3 Research Questions`, `1.4 Significance of the Study`.
  - `manuscript/02-literature-review.md`: `# Chapter 2: Literature Review` -> `2.1 Conceptualization of Anxiety`, `2.2 Consecutive Interpreting: Characteristics and Cognitive Demands`, `2.3 Interpreting Anxiety as a Distinct Construct`, `2.4 Empirical Studies on Anxiety-Provoking Factors in Consecutive Interpreting` (`2.4.1`–`2.4.7`, Table 2.1), `2.5 Comparative Evaluation of Frameworks and Conceptual Framework for the Present Study` (`2.5.1`–`2.5.2`, Table 2.2, Figure 2.1), `2.6 Research Gaps`.
  - `manuscript/06-references.md`: `# References` (75 entries).
- **Forbidden Section Check:** **0** Abstract sections/files, **0** Methodology chapters or methods/sampling/SPSS stubs, **0** Expected Outcomes, **0** Proposed Timeline, **0** Appendices. *(Note: Pre-merge Chapter 2 split drafts `02a-litrev-foundations.md` and `02b-litrev-factors.md` exist in `manuscript/`; final root `main.md`/`main.docx` assembly should compile only `01-introduction.md`, `02-literature-review.md`, and `06-references.md`.)* **STATUS: PASS.**

---

## 2. Humanizer (`blader/humanizer` v4.0.0) Cleanliness Audit

Audited programmatically and by full close reading against `tools/humanizer/SKILL.md` (§1–§26):

| Humanizer Rule (`blader/humanizer` v4.0.0) | Automated / Manual Count | Assessment | Status |
|---|---|---|---|
| **§8 Em dashes (`—`) & en dashes as clause connectors** | **0** em dashes (`0` in Ch. 1, `0` in Ch. 2); **0** en dashes in body prose | Clauses joined cleanly with commas, semicolons, colons, and periods. | **PASS** |
| **§12 Overused stock AI words** (`additionally`, `bolstered`, `crucial`, `delve`, `enduring`, `enhance`, `garner`, `highlight`, `interplay`, `intricate`, `landscape`, `meticulous`, `pivotal`, `robust`, `showcase`, `tapestry`, `testament`, `underscore`, `vibrant`, `foster`, `multifaceted`, `nuanced`, `comprehensive`) | **0** occurrences across Ch. 1 and Ch. 2 | Direct, plain academic verbs throughout. | **PASS** |
| **§1 `not merely` / `not just` / `not only` staging** | **0** occurrences | Two remaining contrasts (`instead of word-level transcoding` L19; `gauges disposition rather than note-taking or teachers` L117) carry concrete substantive information in both halves, explicitly permitted by §1. | **PASS** |
| **§2 One-line closers & dramatic fragments** | **0** occurrences | `overall` appears only as a descriptive adjective (`overall anxiety levels`, `overall severity`). | **PASS** |
| **§3–§5 Deep sayings, staged run-ups, arguing with no one** | **0** occurrences | Paragraphs open directly on claims without throat-clearing. | **PASS** |
| **§15 Shallow decorative `-ing` tack-ons** | **0** shallow tack-ons | Participial clauses in Ch. 2 (`confirming that...`, `showing...`, `leaving 56% unique...`) report verified empirical findings supported by the cited study (explicitly permitted by §15). | **PASS** |
| **§16 Sales language / inflated significance** | **0** occurrences | Restrained, evidence-bound academic tone. | **PASS** |
| **§18 `serves as` / `operates as` / `functions as` circumlocutions** | **0** occurrences | Uses direct verbs (`is`, `are`, `has`, `combines`, `anchors`). | **PASS** |
| **§19 Decorative bolding & §20 horizontal rules** | **0** decorative bolds; **0** horizontal rules | Bold restricted strictly to **RQ1**–**RQ3** labels (`Ch1:19–21`) and APA 7th **Table 2.1**, **Table 2.2**, and **Figure 2.1** titles (`Ch2:91, 121, 144`). | **PASS** |
| **§21 Curly quotes (`“”‘’`)** | **0** occurrences across Ch. 1, Ch. 2, and References | Uniform straight ASCII quotes throughout. | **PASS** |
| **Natural human rhythm & sentence variation** | Verified by full close reading | Sentences vary naturally in length and syntactic opening across Ch. 1 and Ch. 2; zero repetitive chatbot cadence. | **PASS** |

---

## 3. Anti-Drift Construct Focus Audit (*Anxiety-Provoking Factors*)

- **Target Construct:** *Anxiety-provoking factors* (causes, triggers, sources, and classroom stressors in consecutive interpreting), NOT "levels of anxiety".
- **Automated Ratio (`check_citations.py`):** **89** factor/trigger/source/stressor terms vs. **4** occurrences of `anxiety level(s)` (ratio **22.3 : 1**).
- **Line-by-Line Verification of All 4 `anxiety level(s)` Mentions:**
  1. `01-introduction.md:9` — *"Mainstream studies have prioritized measuring overall anxiety levels with general instruments..."* (contrastive critique of prior severity tradition).
  2. `01-introduction.md:9` — *"general anxiety levels alongside teacher intervention (Tran, 2025)"* (accurate summary of Tran's scope to establish the gap).
  3. `01-introduction.md:27` — *"shifts inquiry from aggregate anxiety levels to concrete consecutive interpreting triggers"* (explicit statement of contribution).
  4. `02-literature-review.md:41` — *"a diagnostic divide separates research measuring *anxiety levels and performance correlations* from research isolating *anxiety-provoking factors*"* (explicit paradigm pivot from Section 2.3 to Section 2.4).
- **Verdict:** **Zero construct drift.** Every mention of `anxiety levels` explicitly contrasts severity measurement against the study's factor-focused inquiry. **STATUS: PASS.**

---

## 4. Mandatory Methodological Caveats Verification

All six mandatory source caveats were checked verbatim across `01-introduction.md` and `02-literature-review.md`:

| Mandatory Caveat | Required Disclosure | Verified Manuscript Locations | Status |
|---|---|---|---|
| **Ferdowsi & Razmi (2024)** | Adopt conceptual 6-category taxonomy ONLY; explicitly flag Table 1 editorial error ranking environmental factors (freq = 15) fourth ahead of output factors (freq = 18); never treat raw counts as statistical proof. | `02-literature-review.md:103` (Table 2.1: `Qualitative; Table 1 flaw`), `132` (Table 2.2: `qualitative, Table 1 flaw`), `138` (full disclosure of freq = 15 vs. freq = 18 error and restriction to conceptual taxonomy only). | **PASS** |
| **Chiang (2006)** | Cite **Appendix A only** (local file contains Appendix A ICAS-44 item pool only; never extrapolate unverified full-dissertation statistics such as *N* = 327 or α > .90). | `02-literature-review.md:33, 55, 61, 67, 73, 79, 96, 117, 128` — every mention explicitly bounded to Appendix A / item pool; **0** unverified dissertation stats. | **PASS** |
| **Wang (2025)** | Explicitly flag mis-mapping of Dong et al.'s (2013) validated IAS dimensions onto "task anxiety, error anxiety, and confidence anxiety"; cite strictly for reflective journaling intervention. | `02-literature-review.md:39` (explicit caveat against replacing Dong et al.'s original structure) and `81` ("cited strictly for journaling because Wang mis-mapped..."). | **PASS** |
| **Tran (2025)** | Explicitly flag lower-tier rapid-review venue (*International Journal of Research and Innovation in Social Science*, three-day peer review 15–18 June 2025); cite strictly as local contextual background. | `02-literature-review.md:89` ("published in a lower-tier rapid-review venue (*International Journal of Research and Innovation in Social Science*, three-day review), it is cited strictly as background") and `184` ("appear in rapid-review venues"). | **PASS** |
| **Sabrina (2025)** | Explicitly flag lower-tier venue and small sample (*N* = 15) as supplementary contextual evidence only. | `02-literature-review.md:51` ("In a lower-tier journal, Sabrina (2025) noted... of 15 trainees"), `75` ("In a lower-tier journal, Sabrina (2025)..."), and `182` ("carry sample or editorial limits"). | **PASS** |
| **Hoang & Ho (2026)** | Explicitly note elite top-10% final-year cohort (*N* = 38, CEFR B2+, high GPA), range restriction explaining null regression (*F*(5, 16.389) = 0.288, *p* = .916), and omission of input, peer, teacher, and lecturer factors. | `01-introduction.md:9` ("elite final-year students"); `02-literature-review.md:85` (exact *F*, *p*, top-10% range restriction, CEFR B2+, high GPA, omitted domains), `107` (Table 2.1), `131` (Table 2.2), and `184` (Gap 3). | **PASS** |

---

## 5. Logical Coherence & Structural Alignment Check

- **Ch. 1 <-> Ch. 2 <-> RQ1–RQ3 Alignment:** Ch. 1 introduces the six-domain framework (`1.2`), states RQ1–RQ3 cleanly (`1.3`), and grounds theoretical/practical significance (`1.4`). Ch. 2 progresses logically from general/SLA anxiety (`2.1`) -> CI cognitive and note-taking mechanics (`2.2`) -> IA autonomy (`2.3`) -> six trigger domains + Vietnamese empirical synthesis (`2.4.1`–`2.4.7`, Table 2.1) -> 7-framework comparative evaluation (`2.5.1`, Table 2.2) -> integrated conceptual framework (`2.5.2`, Figure 2.1) -> four research gaps (`2.6`) mapped 1-to-1 onto RQ1–RQ3.
- **Section 2.3 -> Section 2.4 Transition:** Clean, non-metalinguistic pivot from aggregate severity vs. factor-oriented paradigms (`02-literature-review.md:41`) directly into domain-by-domain trigger synthesis (`02-literature-review.md:45`).
- **Acronym Hygiene:** Zero duplicate acronym re-definitions within Chapter 1 or within Chapter 2; all Table 2.1 and Table 2.2 abbreviations defined alphabetically in APA 7th `*Note.*` captions.
- **Mermaid Conceptual Diagram (`Figure 2.1`):** Valid `flowchart LR` syntax (`02-literature-review.md:147–176`), quoted node labels, clean routing of C2–C4 -> M1 (Cognitive-Capacity Saturation), C1/C5/C6 -> M2 (Threat & Coping Appraisal), M1 -> M2 -> M3 (Attentional Control Disruption) -> Out (`RQ1-RQ3`), with 100% local-file-backed alphabetized citations inside nodes. **STATUS: PASS.**
