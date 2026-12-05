# Citation & Source Integrity Audit (`reviews/audit-citations-apa7.md`)

**Auditor:** Independent Verifier (`@verifier`)  
**Scope:** `manuscript/01-introduction.md`, `manuscript/02-literature-review.md`, `manuscript/06-references.md`, `research/SOURCE_REGISTRY.md`, `research/READING_NOTES.md`

---

## 1. Automated Check (`python3 scripts/check_citations.py --strict`)

- **Exit Code:** `0` (**PASS**)
- **Exact Output:**
  - `Word counts: Ch1=1259 (target 1200-1500), Ch2=4952 (target 4500-5200), Total=6211`
  - `References parsed: 49 (unique keys: 49)`
  - `Unique in-text citation keys: 49`
  - `Orphan in-text citations (missing in 06-references.md): 0 -> []`
  - `Uncited references (in 06-references.md but not in Ch1/Ch2): 0 -> []`
  - `Placeholders found: 0 -> []`
  - `Anti-drift ratio: factor/trigger/source terms=117 vs 'anxiety level(s)'=5`
  - `Alphabetical order violations in 06-references.md: []`

---

## 2. 100% Citation & Registry Parity

- **In-Text -> `06-references.md`:** **49 / 49 true citation keys matched (100% parity; 0 true orphans).**
- **`06-references.md` -> Ch1/Ch2:** **49 / 49 references cited (0 uncited entries).**
- **`06-references.md` -> `research/SOURCE_REGISTRY.md`:** **49 / 49 entries verified in `SOURCE_REGISTRY.md`** (the 50th registry entry, `Chang_2016`, is unused in Ch1/Ch2 and appropriately excluded from `06-references.md`).

---

## 3. APA 7th Formatting Audit

| Check | Result | Details |
|---|---|---|
| `&` inside parentheses vs. `and` in narrative | **PASS** | 0 violations in running prose (`&` appears only inside Table 2.1, Table 2.2, and Figure 2.1 labels, which is APA-acceptable). |
| `et al.` for 3+ authors from first citation | **PASS** | 0 instances of 3+ authors written out in Ch1 or Ch2. |
| Alphabetical order in `06-references.md` | **PASS** | 0 alphabetical order violations across all 49 entries. |
| Alphabetical order in multi-work parentheticals | **PASS (1 Minor)** | Running prose is strictly alphabetical. *Minor:* Figure 2.1 box `M2` (`02-literature-review.md:139`) lists `(Lazarus & Folkman, 1984; Bandura, 1997; Spielberger, 1983; Horwitz et al., 1986)` non-alphabetically. |
| Sentence case in titles | **PASS** | Verified across all 49 entries in `06-references.md`. |
| Italicized journals & volumes | **PASS** | Verified across all journal entries (`*Journal*, *Vol*(Issue)`). |
| `https://doi.org/...` without trailing periods | **PASS** | 0 trailing periods on any DOI or URL in `06-references.md`. |

---

## 4. Key Statistics, Claims & Mandatory Caveats Cross-Check

| Source | Claimed in Ch1/Ch2 | Verified Against Registry / Notes / Extracted Text | Status |
|---|---|---|---|
| **Dong et al. (2013)** | *N* = 245; $\alpha = .92$; test–retest $\alpha = .84$ (*n* = 60); 3 dimensions (enormity, service nature, general confidence); *r* = .438 (trait), −.380 (SE), .594 (speaking), .664 (listening, *p* < .001); 44% shared / 56% unique variance; IAS mean 3.27 vs. 2.58 / 2.15 | Matches `READING_NOTES.md` and `Dong_Chen_Yu_2013_IAS_CNKI.txt` (lines 169, 201–214, 238). | **PASS** |
| **Chiang (2006, 2009, 2010)** | *N* = 327 (2006 ICAS-44); *N* = 213 (2010); IA > FLA; trait anxiety unrelated to grades while FLA predicts grades controlling for trait anxiety | Matches `SOURCE_REGISTRY.md` (#6–8) and `READING_NOTES.md` (§1.6). | **PASS** |
| **Xing (2025)** | *N* = 64; *r* = −.708 (*p* < .01) anxiety–performance; *r* = .711 proficiency; proficiency moderates anxiety | Matches `SOURCE_REGISTRY.md` (#12) and `READING_NOTES.md` (§1.8). | **PASS** |
| **Hoang & Ho (2026)** | *N* = 38 (*n* = 10 interviews), top 10% elite sample; 25-item Consecutive ILA; STM *M* = 3.75 (*SD* = 0.69), listening *M* = 3.63 (*SD* = 0.66), note-taking *M* = 3.51 (*SD* = 0.82), public speaking *M* = 3.04 (*SD* = 0.79); null regression | Matches `SOURCE_REGISTRY.md` (#2) and `READING_NOTES.md` (§1.2). | **PASS** |
| **Yan & Liang (2022)** | *N* = 49 (20 UG, 29 PG); 15-item ICFLA ($\alpha = .86$); 4 factors; CI *r* = −.29 (*p* = .04); shorter DD under anxiety | Matches `SOURCE_REGISTRY.md` (#4) and `READING_NOTES.md` (§1.4). | **PASS** |
| **Zhao (2022)** | *N* = 53 senior UG; anxiety (not WM or proficiency) predicts fillers and repetitions in E–C CI | Matches `SOURCE_REGISTRY.md` (#5) and `READING_NOTES.md` (§1.5). | **PASS** |
| **Xiao (2025)** | *N* = 15 interviews, *N* = 268 survey; IASM (4 sources mediated by ISE); stakeholder factors persist for pros | Matches `SOURCE_REGISTRY.md` (#3) and `READING_NOTES.md` (§1.3). | **PASS** |
| **Ferdowsi & Razmi (2024)** | *N* = 30; qualitative 6-category taxonomy ONLY; Table 1 frequency flaw (env=15 ranked ahead of output=18) explicitly noted; raw counts never cited as statistical evidence | Matches `DECISIONS.md`, `SOURCE_REGISTRY.md` (#1), and `READING_NOTES.md` (§1.1). | **PASS** |
| **Tran (2025)** | *N* = 63 students, 2 teachers; *IJRISS* 3-day review caveat (15–18 Jun 2025) explicitly stated; cited strictly as local contextual background | Matches `SOURCE_REGISTRY.md` (#15) and `READING_NOTES.md` (§2.2). | **PASS** |
| **Wang (2025)** | Journaling reduced 1 dimension (*p* = .043), 2 unchanged (*p* = .292, .403); explicitly flags mis-mapping of Dong et al. (2013) dimensions | Matches `SOURCE_REGISTRY.md` (#11) and `Wang_2025_Frontiers_Psychology.txt` (lines 421–442). | **PASS** |
