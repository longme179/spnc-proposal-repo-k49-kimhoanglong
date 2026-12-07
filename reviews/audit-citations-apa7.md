# Citation, 100% Local-File Parity & APA 7th Audit (`reviews/audit-citations-apa7.md`)

**Auditor:** Independent Verification & Local-File Parity Auditor (`@local-auditor`)  
**Scope:** `manuscript/01-introduction.md`, `manuscript/02-literature-review.md`, `manuscript/06-references.md`, `research/LOCAL_PAPER_MAP.json`, `research/papers/` (76 files), and `research/extracted/` (76 extracted text files)  
**Final Verdict:** **PASS** (**0 Critical**, **0 Moderate**, **0 Minor** defects remaining after Round 2 verification; 2 Round 1 Moderate defects and 1 Minor typo resolved and re-verified)

---

## 1. Automated Verification (`python3 scripts/check_citations.py --strict`)

- **Exit Code:** `0` (**PASS**)
- **Exact Final Output:**
  ```text
  Word counts: Ch1=804 (target 650-850), Ch2=6287 (target 5600-6800), Total=7091
  Humanizer diagnostics: em_dashes=0, stock_ai_words=0 ([]), not_merely_staging=0
  References parsed: 75 (unique keys: 74)
  Unique in-text citation keys: 74
  Orphan in-text citations (missing in 06-references.md): 0 -> []
  Uncited references (in 06-references.md but not in Ch1/Ch2): 0 -> []
  Placeholders found: 0 -> []
  Anti-drift ratio: factor/trigger/source terms=89 vs 'anxiety level(s)'=4
  Alphabetical order violations in 06-references.md: []
  Non-local citations (NO file in research/papers/): 0 -> []
  Broken/missing local files: 0 -> []
  ```

---

## 2. 100% Local-File & Reference Parity Audit (75 / 75 Sources; 76 / 76 Files)

Every single one of the **75** reference entries in `manuscript/06-references.md` was verified 1-to-1 against `research/LOCAL_PAPER_MAP.json`, `research/papers/`, and `research/extracted/`:

- **`manuscript/06-references.md` entries:** **75** (producing **74** unique `(first_surname, year)` parser keys because `Tran, P. L., & Do, M. H. (2022)` and `Tran, T. T. L. (2022)` share `('Tran', '2022')` — both explicitly verified present in `06-references.md` AND explicitly cited in prose as `Tran & Do, 2022` and `Tran, 2022`).
- **`research/LOCAL_PAPER_MAP.json` entries:** **75 / 75** matched 1-to-1 with `manuscript/06-references.md` (**0 non-local citations**).
- **`research/papers/` files:** **76 / 76** valid, non-empty PDF/HTML source files (all 75 mapped sources + `Horwitz_1986_FLCAS_scale_instrument.pdf` accompanying `Horwitz_Horwitz_Cope_1986_MLJ_article.pdf`). Every `.pdf` verified for valid `%PDF-` magic header and file size >= 3,000 bytes (**0 corrupted or tiny files**).
- **`research/extracted/` files:** **76 / 76** valid, non-empty extracted `.txt` files (all 75 mapped extractions + `Horwitz_1986_FLCAS_scale_instrument.txt`), every file >= 3,000 bytes (**0 missing or empty extractions**).
- **In-Text <-> Reference Parity:** **0 orphan citations**, **0 uncited references**, **0 placeholders**.

---

## 3. Full-Text Spot-Check of Newly Downloaded PDFs (15+ Core Extractions Audited Directly)

Beyond verifying all 75 metadata entries and DOIs, direct line-level verification was performed against `research/extracted/` texts for **15 newly downloaded PDFs** (including all 10 required spot-checks) plus 20+ additional local extractions to confirm **zero hallucinated statistics, zero wrong affiliations, and zero misattributions**:

| Extracted Text File | Manuscript Claims Checked (`01-introduction.md` & `02-literature-review.md`) | Direct Primary Verification (`research/extracted/`) | Status |
|---|---|---|---|
| `Gile_1999_Hermes_Tightrope.txt` | Effort Models (L, P, M, C); Tightrope Hypothesis tested on 10 professionals showing errors/omissions across varied segments and repeat renditions (`Ch1:5`; `Ch2:21, 55, 61, 63, 140`). | Confirmed verbatim: Abstract (L8–17: 10 professionals, varied segments, repeat performance new e/o's, tightrope hypothesis), L54–60 (L, P, M), L145–147 (Coordination C). | **PASS** |
| `Pochhacker_1995_Hermes_Interpreting.txt` | Functionalist / situated communicative action model of conference interpreting (`Ch2:19`, paired with `Pöchhacker, 2006` healthcare/community interpreting). | Confirmed verbatim: Abstract (L8–20: Vermeer functionalist/skopos model of SI as situated professional course of action, "text-in-situation-&-culture" L119). | **PASS** |
| `Derakshan_Smyth_Eysenck_2009_PBR_ACT.txt` | ACT task-switching experiment: high state anxiety slowed shifting efficiency most sharply under high complexity and absent cues, lowering processing efficiency even when preserving performance effectiveness (`Ch1:7, 27`; `Ch2:11, 27, 49, 142`). | Confirmed verbatim: Abstract & Method (L21–30, L78–118: task-switching vs. repetitive, high/low rule complexity, cues present/absent; state anxiety reduces attentional control / shifting efficiency). | **PASS** |
| `Wang_Zou_2026_PsychResearch.txt` | *N* = 30 undergraduate trainees on 80s, 140s, and 200s English CI segments; non-linear drop in note-decoding effectiveness steepest 80–140s; worsening note structure, cognitive overload, higher IA correlating more strongly on longer segments; validates Gile's Tightrope Hypothesis in Phase 2 (`Ch1:5`; `Ch2:27, 57, 63, 106, 140`). | Confirmed verbatim: Abstract (L15–24: 30 undergraduate interpreting students; 80s, 140s, 200s; steepest decline 80s–140s; cognitive overload & note-structure breakdown; empirical validation of Gile's tightrope hypothesis for Phase Two). | **PASS** |
| `Korpal_2026_TI_EmotionInterpreting.txt` | *N* = 30; bidirectional English–Polish interpreting of neutral, positive, and negative sentences; affect-laden sentences produced more errors than neutral ones; L1-to-L2 produced more errors without lowering propositional scores (`Ch2:31, 51, 67`). | Confirmed verbatim: Abstract (L23–33) & §2.1 Participants (L213: "a sample of thirty professional interpreters was recruited" in both studies). | **PASS** |
| `Zhuang_Chen_2025_PLoSONE_CI_Errors.txt` | PACCEL-S C–E CI corpus; improper speech flow densest error type ahead of grammatical errors, semantic deviations, and information defaults; improper speech flow, semantic deviation, and information default correlated negatively with scores; tied to proficiency, interpreting skills, and emotional regulation (`Ch1:31`; `Ch2:37, 69`). | Confirmed verbatim: Abstract (L19–36) & Introduction (L67–87). | **PASS** |
| `Huynh_Nguyen_2019_TPLS.txt` | University of Foreign Language Studies, The University of Danang; *N* = 37 third-year English majors; favorable views of Moodle-based flipped interpreting classroom (`Ch2:89, 184`). | Confirmed verbatim: Header (L11–14: University of Foreign Language Studies, The University of Danang), Abstract (L20–25), §III.A Participants (L157–168: 37 third-year undergraduate English-majored students). | **PASS** |
| `Nguyen_2025_VNUJFS_MockConferenceInterpreting.txt` | VNU-ULIS; *N* = 26 senior students; action research showing mock conferences significantly increased academic motivation (`Ch2:89, 184`). | Confirmed verbatim: Header (L11: VNU University of Languages and International Studies), Abstract (L25–29: 26 senior students, significant increase in academic motivation). | **PASS** |
| `Krashen_1982_Principles_Practice_SLA.txt` | Affective Filter Hypothesis (high anxiety, low self-confidence, weak motivation form an emotional barrier blocking comprehensible input) (`Ch2:13, 142`). | Confirmed verbatim: 1982 Pergamon Press text (Internet edition), Chapter II.A.5 "The Affective Filter hypothesis" (p. 30). | **PASS** |
| `Kohn_AlblMikasa_2002_LANSTTS_NoteTaking.txt` | Cognitive linguistics & Relevance Theory framing CI notes as an individualized *notation language* generating fragmentary *notation texts* reconstructed in Phase 2 (`Ch2:25, 61`). | Confirmed verbatim: Abstract (L14–21: cognitive approach, LANGUAGE and DISCOURSE, Relevance Theory), §2 (L105: "notation language"). | **PASS** |
| `Nguyen_Nguyen_2020_VNUJFS_ShadowingInterpreting.txt` | Hanoi University of Industry (HaUI); *N* = 54 third-year students; shadowing alone produced minimal fluency gains (`Ch2:89, 184`). | Confirmed verbatim: L8, L22–24 ("54 third-year students at the Faculty of Foreign Languages (FFL), HaUI"). | **PASS** |
| `Nguyen_Ngo_2024_VNUJFS_SmartClassInterpreting.txt` | HaUI; *N* = 54 students + 2 focus groups (5 students, 5 lecturers); smart classrooms aided motivation, time management, speaking, deciphering, and delivery despite technical limits (`Ch2:89, 184`). | Confirmed verbatim: L10, L20–22 ("survey questionnaires with 54 English majored students... two focus group interviews (one with 5 students and another with 5 lecturers)"). | **PASS** |
| `Nguyen_Lam_2026_VNUJFS_ChatGPT_InterpretingSRL.txt` | *n* = 178 surveys, 24 focus-group interviews, 80 guided reflections at a Vietnamese university; ChatGPT used for linguistic and emotional SRL support constrained by proficiency (`Ch2:89, 184`). | Confirmed verbatim: L25–26, L253–258. **Round 1 Defect M-2a fixed:** replaced `"a HaUI and VNU-ULIS study"` (author affiliations) with `"a Vietnamese university study"` matching §3.1 anonymized single site. | **PASS (R2)** |
| `Ho_Truong_2022_VNUJFS_VietnameseSpeakingAnxiety.txt` | *N* = 297 non-English-majored freshmen + 24 focus-group interviewees at a Vietnamese public university; anxiety peaked during teacher questioning, oral tests, and presentations due to face-saving, language gaps, and grade worry (`Ch2:15, 89, 184`). | Confirmed verbatim: L17–28, L335–358. **Round 1 Defect M-2b fixed:** replaced UEH author-affiliation site inference with `"Vietnamese public-university freshmen"` (L15) and `"non-English-majored freshmen (24 interviewees) at a Vietnamese public university"` (L89). | **PASS (R2)** |
| `Tran_2022_IJTESOL_VietnameseSpeakingAnxiety.txt` | *N* = 150 students and 4 speaking teachers; speaking inhibition traced to learner, teacher, and contextual triggers (`Ch2:15, 89, 184`). | Confirmed verbatim: Abstract (L23: "150 students and four speaking teachers"). | **PASS** |

Additional sample sizes, metrics, and affiliations spot-checked directly in `research/extracted/` and confirmed 100% accurate:
- `Han_Fan_Wang_2020_Frontiers_STAI.txt` (*N* = 2,117 Chinese university students); `Carlucci_2018_Frontiers_STICSA_StateTraitAnxiety.txt` (*N* = 2,938 adults); `AlemanyArrebola_2020_Frontiers_SelfEfficacy_StateTrait.txt` (*N* = 427 undergraduates); `Dewaele_Witney_2018_LTR_TeacherLearnerAnxiety.txt` (*N* = 189 learners); `Russell_Winston_2014_TI_InterpretingProcess.txt` (*N* = 12 educational interpreters); `Song_Song_2023_Frontiers_CI_ExecutiveFunctions.txt` (*N* = 48 unbalanced Chinese-Japanese bilinguals); `Amos_Hartsuiker_2023_PLoSONE_InterpretingListening.txt` (two experiments, *N* = 36 Dutch-English bilinguals each); `Chen_2017_TI.txt` (*N* = 5 NAATI-certified professionals); `Sheng_2024_PLoSONE_InterpretingKnowledge.txt` (112 assessed concept maps); `Yang_Mu_2024_IJCETI_PreTaskPrep_CI_CogLoad.txt` (*N* = 30 MTI trainees); `Yu_Shao_2025_LANSTTS_ASR_CI_CognitiveLoad.txt` (*N* = 24 trainees); `Zhang_Jing_2025_Frontiers_CI_GesturesFluency.txt` (*N* = 17 interpreting students); `Guo_Guo_2024_HSSC_CI_Quality.txt` (*N* = 107 conference attendees); `Yang_Hou_Chen_2025_Frontiers_PeerAssessment.txt` (*N* = 30 undergraduates); `Kuang_Li_2026_Frontiers_AI_CI.txt` (*N* = 22 trainees); `Mohammed_Mustafa_2023_TI_OnlineCI.txt` (*N* = 137 Iraqi students: 76 CI, 61 SI); `Tran_Do_2022_VNUJFS.txt` (5 VNU-ULIS raters, 10 E-V CI tests); `Dang_Do_2025_VNUJFS.txt` (Diplomatic Academy of Vietnam, *N* = 8 third-year students); `Phuong_Lam_2023_CTU.txt` (Can Tho University, *N* = 160); `Chiang_2006_AppendixA_ICAS44_reconstructed.txt` (all 19 cited item numbers #15, #19, #21–#24, #28, #31, #33–#39, #41–#44 verified verbatim; Appendix A scope strictly respected).

---

## 4. APA 7th Mechanics Audit (`01-introduction.md`, `02-literature-review.md`, `06-references.md`)

| APA 7th Criterion | Status | Verification Details |
|---|---|---|
| `&` inside parentheses vs. `and` in narrative prose | **PASS** | 0 violations across Ch. 1 and Ch. 2 running prose (`&` outside parentheses appears strictly inside Table 2.1, Table 2.2, and Figure 2.1 labels per APA 7th §8.17). |
| `et al.` for 3+ authors from first citation | **PASS** | Verified programmatically against author counts of all 75 entries in `06-references.md`: 0 two-author works cited with `et al.`, 0 three-or-more-author works spelling out coauthors. |
| Distinct author teams separated by semicolons (§8.12) | **PASS (R2)** | Fixed Round 1 Defect M-1 (`02-literature-review.md:184`): split `Nguyen et al., 2020, 2024, 2026` into `Nguyen et al., 2020; Nguyen et al., 2024; Nguyen et al., 2026`. All remaining comma-collapsed multi-year citations (`Pöchhacker, 1995, 2006`; `Chen, 2016, 2017, 2018, 2020`) are strictly identical single-author sets. |
| Disambiguation of `Tran` & `Nguyen` & `Dang & Do` & `Chen` | **PASS** | `Tran & Do (2022)` vs. `Tran (2022)` vs. `Tran (2025)` cleanly separated; all 4 `Nguyen` entries properly ordered (`Nguyen, H. Y., 2025` -> `Nguyen, T. H., ... 2020` -> `Nguyen, T. M. T., Lam, ... 2026` -> `Nguyen, T. M. T., Ngo, ... 2024` per §9.46 second-author tie-break); `Dang & Do (2025)` matches printed PDF order; `Chen (2016, 2017, 2018, 2020)` ordered chronologically. |
| Alphabetical order in multi-work parentheticals & `06-references.md` | **PASS** | 0 alphabetical ordering violations in Ch. 1, Ch. 2, Figure 2.1, or `06-references.md` (verified letter-by-letter across all 75 entries, including diacritics ignored per §9.44 for `Pöchhacker` and `Arumí Ribas`, initials tie-breaking for `Han`, `Nguyen`, `Tran`, `Wang`, `Yang`, and single-author before multi-author for `Zhao, N., 2022` before `Zhao, N., Cai, Z. G., & Dong, Y., 2023`). |
| Sentence case titles, `PLOS ONE` all-caps, & italic rules | **PASS** | All 5 `*PLOS ONE*` entries properly capitalized all-caps (`Amos et al., 2023`; `Koshkin et al., 2018`; `Sheng, 2024`; `Zhao et al., 2023`; `Zhuang & Chen, 2025`); 0 italicized issue numbers; 51 en-dash page ranges (`–`), 0 hyphen page ranges. |
| Non-English bracketed translations (§9.38) | **PASS** | `Dong, Y., Chen, H., & Yu, Z. (2013). 口译焦虑量表的研制 [Developing an interpreting anxiety scale]. *外语界* [Foreign Language World], (6), 57–64.` — bracketed translations strictly unitalicized. |
| DOI/URL formatting | **PASS** | Uniform `https://doi.org/...` scheme with **0 trailing periods** across all 75 entries; 63/75 DOIs directly verified inside extracted PDFs, remaining 12 verified against Crossref/OJS/repository metadata; `Yang & Mu (2024)` confirmed no DOI on published PDF. |
| Table `*Note.*` abbreviation definitions (§7.14) | **PASS** | Both Table 2.1 (`02-literature-review.md:109`) and Table 2.2 (`02-literature-review.md:134`) define **100%** of table abbreviations in strict alphabetical order (**0 undefined abbreviations**). |
| Typography & statistical notation | **PASS (R2)** | Fixed Round 1 Minor typo m-1 (`02-literature-review.md:115` stray space in `FLCAS ( α`). 0 raw LaTeX tokens, 22 Unicode minus signs (`−`), italicized statistical symbols (`*N*`, `*n*`, `*M*`, `*SD*`, `*r*`, `*p*`, `*b*`, `*F*`). |

---

## 5. Round 1 -> Round 2 Audit Resolution Log

| ID | Severity | Owner | File & Lines | Round 1 Finding (#69) | Round 2 Resolution & Verification (#70) |
|---|---|---|---|---|---|
| M-1 | Moderate | `@local-ch2b` | `02-literature-review.md:184` (`02b:142`) | Collapsed three distinct `Nguyen` author teams (`2020`, `2024`, `2026`) into comma-separated years (`Nguyen et al., 2020, 2024, 2026`), violating APA 7th §8.12. | **RESOLVED & VERIFIED:** Updated to `(Huynh & Nguyen, 2019; Nguyen, 2025; Nguyen et al., 2020; Nguyen et al., 2024; Nguyen et al., 2026)`. |
| M-2 | Moderate | `@local-ch2b` | `02-literature-review.md:15, 89` (`02b:47`) | Conflated author affiliations with anonymized research sites for `Nguyen et al. (2026)` ("a HaUI and VNU-ULIS study" vs. single anonymized university in PDF §3.1) and `Ho & Truong (2022)` ("University of Economics Ho Chi Minh City" / "Ho Chi Minh City freshmen" vs. "a public university in Vietnam" in PDF Abstract & §3.1). | **RESOLVED & VERIFIED:** Updated L89 to `"a Vietnamese university study"` (`Nguyen et al., 2026`) and `"among 297 non-English-majored freshmen (24 interviewees) at a Vietnamese public university"` (`Ho & Truong, 2022`), and L15 to `"among 297 Vietnamese public-university freshmen"`. |
| m-1 | Minor | `@local-ch2b` | `02-literature-review.md:115` (`02b:73`) | Stray space inside opening parenthesis: `FLCAS ( α = .93`. | **RESOLVED & VERIFIED:** Corrected to `FLCAS (α = .93`; 0 parenthetical spacing defects across Ch. 1 and Ch. 2. |
