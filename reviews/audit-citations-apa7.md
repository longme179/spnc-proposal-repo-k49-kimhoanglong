# Citation, APA 7th & Source Integrity Audit (`reviews/audit-citations-apa7.md`)

**Auditor:** Independent Verifier & Adversarial Peer-Review Auditor (`@auditor-v2`)  
**Scope:** `manuscript/01-introduction.md`, `manuscript/02-literature-review.md`, `manuscript/06-references.md`, `research/SOURCE_REGISTRY.md`, `research/READING_NOTES.md`, `research/FRAMEWORK_MATRIX.md`, and primary full-text extractions in `research/extracted/` (24 files / 23 unique sources)  
**Final Verdict:** **PASS** (**0 Critical**, **0 Moderate** defects remaining after Round 2 verification; 5 Round 1 Moderate defects resolved and re-verified)

---

## 1. Automated Verification (`python3 scripts/check_citations.py --strict`)

- **Exit Code:** `0` (**PASS**)
- **Exact Final Output:**
  ```text
  Word counts: Ch1=1215 (target 1050-1250), Ch2=7192 (target 6400-7200), Total=8407
  References parsed: 78 (unique keys: 78)
  Unique in-text citation keys: 78
  Orphan in-text citations (missing in 06-references.md): 0 -> []
  Uncited references (in 06-references.md but not in Ch1/Ch2): 0 -> []
  Placeholders found: 0 -> []
  Anti-drift ratio: factor/trigger/source terms=124 vs 'anxiety level(s)'=3
  Alphabetical order violations in 06-references.md: []
  ```

---

## 2. 100% Citation & Source Registry Parity (78 / 78)

- **In-Text Citations -> `manuscript/06-references.md`:** **78 / 78** unique citation keys matched (**100% parity; 0 orphans**).
- **`manuscript/06-references.md` -> Ch. 1–2 In-Text Citations:** **78 / 78** reference entries actively cited (**0 uncited references**).
- **`manuscript/06-references.md` -> `research/SOURCE_REGISTRY.md` (Sections 1–5):** **78 / 78** active registry entries matched (**23 `[FULL-TEXT VERIFIED]`** across 24 extracted files + **55 Crossref/OpenAlex metadata/abstract-verified** sources).
- **Excluded / Out-of-Scope Sources (`SOURCE_REGISTRY.md` Section 6):** **0 occurrences** across `01-introduction.md`, `02-literature-review.md`, and `06-references.md` (`Braun & Clarke, 2006` and unverifiable `Lai & Liu, 2012` confirmed completely absent).
- **Verified Exact Author Orders & Disambiguations:**
  - `Dang, P. N., & Do, T. T. P. (2025)` (`Dang & Do, 2025` — verified against printed VNU-ULIS PDF `Do_Dang_2025_VNUJFS.txt`; 0 legacy `Do & Dang` occurrences).
  - `Song, Q., Yanamoto, D., Lin, X., Li, J., & Fei, X. (2026)` (`Song et al., 2026` — Crossref-verified order & initials).
  - `Chang, K. C. C. (2016)` (21-item STAQ, *T&I Review*) cleanly separated from `Huh, J. (2016)` (*N* = 26 Korean graduate trainees, *The Journal of Translation Studies*).

---

## 3. APA 7th Mechanics Audit (`01-introduction.md`, `02-literature-review.md`, `06-references.md`)

| APA 7th Criterion | Status | Verification Details |
|---|---|---|
| `&` inside parentheses vs. `and` in narrative prose | **PASS** | 0 violations in running prose across Ch. 1 and Ch. 2 (`&` appears outside parentheses solely inside Tables 2.1–2.2 and Figure 2.1 node labels, per APA 7th §8.17). |
| `et al.` for 3+ authors from first citation | **PASS** | 0 instances of 3+ authors spelled out in Ch. 1 or Ch. 2; all 1-, 2-, and 3+-author citation forms verified against `06-references.md`. |
| Alphabetical order in multi-work parentheticals | **PASS** | 100% alphabetical across all multi-citation parentheticals in Ch. 1, Ch. 2, and Figure 2.1 (`M2`: `Bandura, 1986, 1997; Horwitz et al., 1986; Lazarus & Folkman, 1984; Spielberger, 1966, 1983`), with chronological ordering for multi-year works by the same author. |
| Strict APA 7th alphabetical order in `06-references.md` | **PASS** | All 78 entries verified for letter-by-letter surname sorting, initials tie-breaking (`Wang, Y., ...` before `Wang, Z.`), single-author before multi-author (`Xing, X., 2025` before `Xing, X., & Zeng, H., 2022`), chronological same-author ordering (`Chiang, 2006, 2009, 2010`), and second-author ordering (`Zhao, N., Cai, Z. G., & Dong, Y., 2023` before `Zhao, N., & Lin, Y., 2025`). |
| Sentence case titles & exact periodical titles | **PASS** | Verified across all 78 entries (proper nouns, acronyms, and post-colon subtitles capitalized). Fixed Round 1 title/journal mismatches on `Chen (2016)` (`...Chinese and English literature.`), `Chen (2017)` (`*The International Journal for Translation & Interpreting Research*`), and `Zhao et al. (2023)` (`*PLOS ONE*`). |
| Italicized journals & volumes; unitalicized issue numbers | **PASS** | 0 italicized issue numbers across all 78 entries (`*Journal*, *Vol*(Issue)` and `*Journal*, (Issue)` for issue-only serials). `Article <id>` locators and `Advance online publication.` properly formatted. |
| Bracketed non-English translations (APA 7th §9.38) | **PASS** | Fixed Round 1 italics defect on `Dong et al. (2013)` (`*外语界* [Foreign Language World]`) and `Kang (2010)` (`*口译中听—译两种焦虑模态的认知心理管窥* [A cognitive-psychological study...]`), matching `Rozan (1956)` and `Huh (2016)`. |
| `https://doi.org/...` links without trailing periods | **PASS** | 0 trailing periods on any DOI or URL across all 78 entries; uniform `https://doi.org/...` scheme; 0 publisher city locations on books. |
| Table notes & abbreviation definitions (APA 7th §7.14) | **PASS** | Fixed Round 1 defect: complete alphabetical `*Note.*` captions added beneath Table 2.1 (`02-literature-review.md:117`) and Table 2.2 (`02-literature-review.md:148`) defining 100% of table abbreviations (0 undefined abbreviations remaining). |
| Statistical typography & Unicode minus signs | **PASS** | 0 raw LaTeX tokens (`$...$`, `\alpha`, `\ge`); consistent Unicode minus (`−`), en-dashes (`–`), and italicized statistical symbols (`*N*`, `*n*`, `*M*`, `*SD*`, `*r*`, `*p*`, `*b*`, `*F*`). |

---

## 4. Key Statistics, Factual Claims & Mandatory Caveats Verification

Every key empirical statistic and mandatory caveat cited in `01-introduction.md` and `02-literature-review.md` was cross-checked directly against `research/READING_NOTES.md` and primary full-text extractions in `research/extracted/`:

| Source | Manuscript Claims (Ch. 1 / Ch. 2) | Primary Verification (`READING_NOTES.md` & `research/extracted/`) | Status |
|---|---|---|---|
| **Dong et al. (2013)** | 20-item IAS; *N* = 245 undergraduates; α = .92; test–retest α = .84 (*n* = 60); 3 dimensions: enormity/difficulty (6), service nature (7), general confidence (7); *r* = .438 (trait), −.380 (SE), .594 (speaking), .664 (listening), *p* < .001; 44% (*r*²) shared / 56% unique variance; IAS mean 3.27 vs. 2.58 / 2.15; predictive (*n* = 56 3rd-yr UG): E–C *r* = −.434 (*p* < .01), total *r* = −.417 (*p* < .01), C–E *r* = −.269 (*p* < .05), trait/SE non-sig. | Verified verbatim against `Dong_Chen_Yu_2013_IAS_CNKI.txt` (§3.3–3.6, Table 2). Round 1 Table 2.1 `UG/PG` error corrected to `*N* = 245 UG (*n* = 56/60)`. | **PASS** |
| **Chiang (2006, 2009, 2010)** | Chiang (2006): 44-item ICAS-44 (+2 open-ended; *N* = 327, α > .90); IA > FLA in severity/prevalence (2006, 2009). Chiang (2010): *N* = 213 using Spielberger's TAI (α = .91) + Horwitz et al.'s 33-item Chinese FLCAS (α = .94); trait anxiety unrelated to mid-term/semester grades while FLA negatively predicted both controlling for trait anxiety. | Verified against `Chiang_2006_AppendixA_ICAS44_reconstructed.txt` and `Chiang_2010_Meta_article_Erudit.txt` (pp. 590–591). Round 1 conflation of Chiang (2010) with ICAS-44 in §2.5.1 and Table 2.2 resolved. | **PASS** |
| **Horwitz et al. (1986)** | 33-item FLCAS; verbatim p. 128 FLA definition; α = .93, 8-week test–retest *r* = .83 (*p* < .001); *N* = 75 Spanish learners. | Verified verbatim against `Horwitz_Horwitz_Cope_1986_MLJ_article.txt` (pp. 128–129). Round 1 misattribution of *N* = 78 removed and corrected to *N* = 75 / *p* < .001. | **PASS** |
| **Dewaele & MacIntyre (2014)** | *N* = 1,746 learners globally; FLE–FLCA *r* = −.36, *p* < .0001, 12.9% shared variance. | Verified verbatim against `Dewaele_MacIntyre_2014_SSLLT.txt`. | **PASS** |
| **Kao & Craigie (2013)** | *N* = 186 Taiwanese student interpreters; coping strategies explained ~42% of interpreting stress variance, led uniquely by avoidance coping. | Verified against `SOURCE_REGISTRY.md` (#70) and `READING_NOTES.md` (§3). | **PASS** |
| **Xiao (2025)** | *N* = 15 interviews; 267 valid surveys (268 in abstract): 141 novices, 86 proficient, 40 professionals. Novices: ELK highest mean (*M* = 4.01, *SD* = 0.48, flattest slope *b* = −.150, *p* = .015), LK (*M* = 3.74, *SD* = 0.62); Table 7.27 correlations: novices STA *r* = −.488 (*p* < .01; *b* = −.434, *p* < .001), proficient IS *r* = −.749 (*p* < .01), pros ELK *r* = −.606 (*p* < .01); pre-to-while drop ~28% pros vs. ~4% novices/proficient. | Verified verbatim against `Xiao_2025_UWTSD_Thesis.txt` (Tables 7.2, 7.3, 7.27, §7.6.6 p. 193) and `READING_NOTES.md` (§1.3). | **PASS** |
| **Hoang & Ho (2026)** | *N* = 38 elite final-year students (*n* = 10 interviews), Hue University (top 10%, CEFR B2+, GPA ≥ 3.4/4.0, low-stakes course exams); 25-item ILA (24 + 1): STM *M* = 3.75 (*SD* = 0.69, α = .725), active listening *M* = 3.63 (*SD* = 0.66, α = .701), note-taking *M* = 3.51 (*SD* = 0.82, α = .783), public speaking *M* = 3.04 (*SD* = 0.79, α = .907); *F*(5, 16.389) = 0.288, *p* = .916. | Verified verbatim against `Hoang_Ho_2026_CTTLE.txt` (pp. 4–7; including authors' explicit "low-stakes setting" phrasing on §3.2.3). | **PASS** |
| **Yan & Liang (2022)** | *N* = 49 (Hong Kong); 15-item ICFLA (α = .86, 65.305% variance, 4 factors: 7, 3, 3, 2 items); CI *r* = −.29 (*p* = .04); shorter dependency distance under anxiety. | Verified verbatim against `Yan_Liang_2022_Frontiers.txt` and `READING_NOTES.md` (§1.4). | **PASS** |
| **Zhao (2022); Zhao et al. (2023); Zhao & Lin (2025)** | *N* = 53 senior UG (E–C CI); anxiety uniquely predicted fillers/repetitions (2022), raised total & syntactic errors and uniquely predicted lexical errors while proficiency/WM reduced conceptual errors (2023), and obstructed conceptual error repair (2025). | Verified against `Zhao_2022_Frontiers.txt`, `Zhao_Cai_Dong_2023_PLoSONE.txt`, and `READING_NOTES.md` (§1.5). | **PASS** |
| **Xing (2025)** | *N* = 64 third-year Chinese UG trainees; anxiety–performance *r* = −.708 (*p* < .01), buffered/moderated by linguistic proficiency (*r* = .711). | Verified verbatim against `Xing_2025_HSSC_Nature.txt` ("64 third-year undergraduate students", *r* = −.708, *r* = .711). | **PASS** |
| **Li & Zhu (2026)** | *N* = 42 graduate T&I trainees (C–E CI); anxiety increased disfluency (buffered by topic familiarity) while lexical diversity/syntactic complexity stayed stable (ACT trade-off); qualitative task-intrinsic & social-evaluative attribution. | Verified against `SOURCE_REGISTRY.md` (#20) and `READING_NOTES.md` (§1.8). | **PASS** |
| **Liu (2024)** | 12-week quasi-experiment (*N* = 90); technology-based practice significantly reduced classroom anxiety and raised ISE & CI test scores. | Verified against `SOURCE_REGISTRY.md` (#16) and `READING_NOTES.md` (§1.8). | **PASS** |
| **Wang et al. (2026)** | *N* = 30 UG trainees (80s, 140s, 200s English CI segments); non-linear note-decoding drop (sharpest 80–140s), note-structure breakdown, overload, and elevated IA validating Gile's Tightrope Hypothesis. | Verified against `SOURCE_REGISTRY.md` (#22) and `READING_NOTES.md` (§1.8). | **PASS** |
| **Ferdowsi & Razmi (2024) [Mandatory Caveat]** | *N* = 30 Iranian UG (5 focus groups); **conceptual 6-category taxonomy adopted ONLY**; explicitly discloses Table 1/prose flaw ranking environmental factors (freq = 15) fourth ahead of output factors (freq = 18) and never cites raw counts as statistical proof (`02-literature-review.md:109, 146, 154`). | Verified verbatim against `Ferdowsi_Razmi_2024_fulltext_HTMLcapture.txt`, `DECISIONS.md`, and `READING_NOTES.md` (§1.1). | **PASS** |
| **Tran (2025) [Mandatory Caveat]** | *N* = 63 students, 2 teachers (Thai Nguyen University); explicitly flags lower-tier venue (*International Journal of Research and Innovation in Social Science*) and 3-day review turnaround (15–18 June 2025); cited strictly as local contextual background (`02-literature-review.md:95, 203`). | Verified verbatim against `Tran_2025_IJRISS.txt` ("Received: 15 June 2025; Accepted: 18 June 2025") and `SOURCE_REGISTRY.md` (#29). | **PASS** |
| **Wang (2025) [Mandatory Caveat]** | Reflective journaling reduced 1 subscale (*p* = .043) while 2 stayed unchanged (*p* = .292, .403); explicitly flags mis-mapping of Dong et al.'s (2013) IAS dimensions onto "task, error, and confidence anxiety" (`02-literature-review.md:43, 87`). | Verified verbatim against `Wang_2025_Frontiers_Psychology.txt` and `SOURCE_REGISTRY.md` (#17). | **PASS** |
| **Sabrina (2025) [Regional Caveat]** | *N* = 15 Indonesian EFL students; mistake fear (80%), low confidence (66%), time pressure (66%); explicitly tagged as lower-tier, small-*N* supplementary ASEAN comparison (`02-literature-review.md:57, 79, 112`). | Verified verbatim against `Sabrina_2025_IJELR.txt` and `SOURCE_REGISTRY.md` (#30). | **PASS** |

---

## 5. Audit Resolution Log (Round 1 Findings -> Round 2 Verified PASS)

| ID | Severity | Owner | File & Lines | Defect Identified in Round 1 (#36) | Round 2 Resolution & Verification (#37, #38) |
|---|---|---|---|---|---|
| M-1 | Moderate | `@litrev-part2` | `02-literature-review.md:125, 138` (now `127, 140`) | Misattributed ICAS-44 (*N* = 327/213) to `Chiang (2006, 2010)`, contradicting §2.3 (L37) and `Chiang_2010_Meta_article_Erudit.txt` (TAI + FLCAS only). | **RESOLVED:** Cleanly separated Chiang (2006; ICAS-44, *N* = 327) from Chiang (2010; TAI α = .91 + FLCAS α = .94, *N* = 213) in Table 2.1, §2.5.1, Table 2.2, and §2.6. |
| M-2 | Moderate | `@litrev-part2` | `02-literature-review.md:104` | Table 2.1 listed Dong et al. (2013) sample as `UG/PG trainees`, contradicting L39 and `Dong_Chen_Yu_2013_IAS_CNKI.txt` (undergraduates only). | **RESOLVED:** Updated Table 2.1 L104 to `*N* = 245 UG (*n* = 56/60)`. |
| M-3 | Moderate | `@litrev-part2` | `02-literature-review.md:123, 136` (now `125, 138`) | Attributed `*N* = 78` (from Horwitz's uncited separate 1986 validation article) directly to `Horwitz et al. (1986)` (*MLJ*). | **RESOLVED:** Corrected L125 & Table 2.2 L138 to `α = .93, r = .83, p < .001 (*N* = 75)`, matching `Horwitz_Horwitz_Cope_1986_MLJ_article.txt` (p. 129). |
| M-4 | Moderate | `@litrev-part2` | `02-literature-review.md:97–116, 131–145` | Tables 2.1 & 2.2 lacked APA 7th §7.14 `*Note.*` definitions for 18+ abbreviations (`STAI`, `DD`, `WM`, `TEM-8`, `CATTI`, `LK/ELK/IS/STA`, etc.), and `IASM` appeared in Table 2.1 before prose definition. | **RESOLVED:** Defined `IASM` in §2.4.1 (L57), eliminated cryptic shorthands (`abs.`, `Env.`, `int.`, `dims.`), and added exhaustive alphabetical `*Note.*` captions on L117 & L148 (0 undefined abbreviations). |
| M-5 | Moderate | `@scout-v2` | `06-references.md:17, 19, 37, 73, 153` | Missing final word `literature` in `Chen (2016)`; legacy/inexact journal titles in `Chen (2017)` and `Zhao et al. (2023)`; italicized bracketed translations in `Dong et al. (2013)` and `Kang (2010)` violating APA 7th §9.38. | **RESOLVED:** All 5 reference entries corrected in `06-references.md` and synced in `research/SOURCE_REGISTRY.md`, `READING_NOTES.md`, and `FRAMEWORK_MATRIX.md`; `check_citations.py --strict` exits `0`. |
