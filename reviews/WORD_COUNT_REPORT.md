# Word Count & Humanizer Report (`reviews/WORD_COUNT_REPORT.md`)

**Verified via:** `python3 scripts/check_citations.py --strict` (EXIT 0) + section parser on `manuscript/01-introduction.md` and `manuscript/02-literature-review.md`.

## 1. Empirical Benchmarking & Proposal Proportions (~10,000-word HCMUE Approach 1 Target)

- **Chapter 1 Empirical Benchmarks (from local extracted papers)**: Chiang (2010): ~539w; Xing (2025): ~579w; Dang & Do (2025): ~600w; Wang (2025): ~690w; Arumí Ribas (2012): ~750w.
- **Target Proportions**: Chapter 1 = `650–850` words (~7–8%); Chapter 2 = `5,600–6,800` words (~60–68%), leaving ~2,600 words for later Methodology, Expected Outcomes, Timeline, and Abstract.

| Chapter / Section | Word Count | Target | Status |
| :--- | :---: | :---: | :---: |
| **Chapter 1: Introduction** (`01-introduction.md`) | **766** | 650–850 | PASS |
| **Chapter 2: Literature Review** (`02-literature-review.md`) | **6,590** | 5,600–6,800 | PASS |
| ↳ Chapter Roadmap | 71 | ~70–100 | PASS |
| ↳ `2.1` Conceptualization of Anxiety | 764 | ~750–900 | PASS |
| ↳ `2.2` Consecutive Interpreting: Characteristics and Cognitive Demands | 809 | ~750–900 | PASS |
| ↳ `2.3` Interpreting Anxiety as a Distinct Construct | 1,080 | ~950–1,100 | PASS |
| ↳ `2.4` Empirical Studies on Anxiety-Provoking Factors (`2.4.1–2.4.7` + Table 2.1) | 2,427 | ~2,100–2,500 | PASS |
| ↳ `2.5` Comparative Evaluation of Frameworks & Conceptual Framework (Table 2.2 + Fig 2.1) | 1,077 | ~950–1,150 | PASS |
| ↳ `2.6` Research Gaps | 362 | ~350–500 | PASS |
| **Combined Body (Ch. 1 + Ch. 2, excl. References)** | **7,356** | ~6,300–7,650 | PASS |
| **Verified APA 7th References** (`06-references.md`) | **78 / 78** | >= 60 | PASS (0 orphans, 0 uncited) |

## 2. Humanizer (`blader/humanizer` v4.0.0) & Anti-Drift Verification

- **Em dashes (`—`) in Ch. 1 & Ch. 2**: **0**
- **Stock AI words (§12)**: **0**
- **`not merely` / `rather than merely` staging (§1)**: **0**
- **Curly quotes in prose (§21)**: **0**
- **Placeholders**: **0**
- **Anti-drift ratio**: **95** factor/trigger/source terms vs. **4** contrastive `anxiety level(s)` mentions
- **Root deliverables**: `main.md` (72,592 bytes) and `main.docx` (72,065 bytes; 314 paragraphs, 3 tables)
