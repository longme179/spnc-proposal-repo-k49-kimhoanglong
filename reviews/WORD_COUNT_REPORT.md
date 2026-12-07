# Word Count & Local-File Parity Report (`reviews/WORD_COUNT_REPORT.md`)

**Verified via:** `python3 scripts/check_citations.py --strict` (**EXIT 0**) + section-level parser on `manuscript/01-introduction.md`, `manuscript/02-literature-review.md`, and `manuscript/06-references.md` (Round 2 post-fix verification).

---

## 1. Exact Chapter & Per-Section Word Counts

| Chapter / Section | Exact Word Count | Target Range | Status |
| :--- | :---: | :---: | :---: |
| **Chapter 1: Introduction** (`manuscript/01-introduction.md`) | **804** | 650–850 | **PASS** |
| ↳ Chapter Heading | 3 | — | — |
| ↳ `1.1` Background of the Study | 380 | — | — |
| ↳ `1.2` Aim of the Research | 109 | — | — |
| ↳ `1.3` Research Questions | 130 | — | — |
| ↳ `1.4` Significance of the Study | 182 | — | — |
| **Chapter 2: Literature Review** (`manuscript/02-literature-review.md`) | **6,287** | 5,600–6,800 | **PASS** |
| ↳ Chapter Title & Roadmap | 69 | ~60–100 | **PASS** |
| ↳ `2.1` Conceptualization of Anxiety | 808 | ~750–900 | **PASS** |
| ↳ `2.2` Consecutive Interpreting: Characteristics and Cognitive Demands | 884 | ~750–900 | **PASS** |
| ↳ `2.3` Interpreting Anxiety as a Distinct Construct | 1,015 | ~900–1,100 | **PASS** |
| ↳ `2.4` Empirical Studies on Anxiety-Provoking Factors (`2.4.1`–`2.4.7` + Table 2.1 & Note) | 2,283 | ~2,100–2,500 | **PASS** |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.1` Individual and Learner-Internal Factors | 228 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.2` Source-Input Factors | 229 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.3` Note-Taking and Cognitive-Coordination Factors | 213 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.4` Output and Target-Language Delivery Factors | 209 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.5` Environmental and Peer-Related Factors | 248 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.6` Teacher, Assessment, and Classroom-Procedural Factors | 225 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.4.7` Empirical Insights from the Vietnamese Tertiary Interpreting Context (+ Table 2.1) | 893 | — | — |
| ↳ `2.5` Comparative Evaluation of Frameworks & Conceptual Framework (`2.5.1`–`2.5.2` + Table 2.2 & Fig 2.1) | 869 | ~800–1,150 | **PASS** |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.5.1` Comparative Evaluation of Existing Anxiety Frameworks and Instruments (+ Table 2.2) | 545 | — | — |
| &nbsp;&nbsp;&nbsp;&nbsp;• `2.5.2` Integrated Conceptual Framework for the Present Study (+ Fig 2.1 caption) | 311 | — | — |
| ↳ `2.6` Research Gaps | 359 | ~350–500 | **PASS** |
| **Combined Body Total (Ch. 1 + Ch. 2, excl. References & Mermaid code)** | **7,091** | 6,250–7,650 | **PASS** |
| **Verified Local-File-Backed APA 7th References** (`manuscript/06-references.md`) | **75 / 75** | 100% local | **PASS** |

*(Note: Subsection word totals inside `2.4` and `2.5` exclude their parent `##` heading and lead-in sentence: `2.4` heading + lead-in = 38 words; `2.5` heading = 13 words; sums reconcile exactly: `69 + 808 + 884 + 1,015 + 2,283 + 869 + 359 = 6,287`.)*

---

## 2. Local-File Parity, Humanizer & Anti-Drift Summary

- **References in `manuscript/06-references.md`:** **75 / 75** (100% cited; **0** orphans; **0** uncited; **0** alphabetical violations).
- **Local source files in `research/papers/`:** **76 / 76** valid files (75 mapped sources + `Horwitz_1986_FLCAS_scale_instrument.pdf`; **0** non-local citations; **0** broken/missing files).
- **Extracted full texts in `research/extracted/`:** **76 / 76** valid `.txt` files (**0** missing/empty extractions).
- **Humanizer (`blader/humanizer` v4.0.0) diagnostics:** `em_dashes = 0`, `stock_ai_words = 0`, `not_merely_staging = 0`, `curly_quotes = 0`, `placeholders = 0`.
- **Anti-drift construct focus ratio:** **89** factor/trigger/source/stressor terms vs. **4** strictly contrastive `anxiety level(s)` mentions (**22.3 : 1**).
