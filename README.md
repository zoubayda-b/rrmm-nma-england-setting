# Relapsed/refractory multiple myeloma: network meta-analysis in the England setting

An independent, educational project building a reproducible network meta-analysis (NMA) of treatments for relapsed/refractory multiple myeloma (RRMM), framed around the NHS England decision problem. A cost-utility analysis will follow only if the clinical evidence and the economic inputs prove sufficient.

> **Status:** Step 1 (clinical landscape) complete. PICO and protocol in development. No literature search, data extraction or analysis has been run yet.

## What this project is, and what it is not

- **It is** a learning and portfolio project, using public sources only, that follows HTA methods standards (NICE DSU technical support documents, PRISMA-P, PRISMA-NMA).
- **It is not** a formal HTA submission, a statement of current NHS access, or clinical advice. NICE status reflects sources checked in December 2026 and may have changed since.

## Setting and approach

| Element | Choice |
|---|---|
| Setting | England; NHS and Personal Social Services perspective |
| Population structure | Line-stratified: 2nd line (1 prior line), 3rd line (2 prior lines), 4th line (3 prior lines). Final structure depends on feasibility. |
| Evidence | Randomised controlled trials first; anchored indirect comparisons (Bucher) for simple paths |
| Candidate primary model | Bayesian random-effects NMA, with frequentist random-effects NMA as a sensitivity analysis, used only if the network is connected and clinically comparable |
| Principle | A disconnected or clinically inappropriate network is never forced into an NMA |

## Step 1: clinical landscape table

[`data/landscape/clinical_landscape_table_rrmm_england.xlsx`](data/landscape/clinical_landscape_table_rrmm_england.xlsx) (CSV copy: [`.csv`](data/landscape/clinical_landscape_table_rrmm_england.csv))

It maps NICE technology appraisals for multiple myeloma by line of therapy, together with the pivotal trial behind each. It defines the decision problem and the candidate comparators before any evidence synthesis.

**Conventions**
- One row per regimen **per NICE recommendation**. The same regimen can appear at more than one line when separate appraisals cover it (for example, lenalidomide + dexamethasone: TA587, TA586 and TA171).
- The *Line* column gives the section where a regimen first becomes available in England. The *PICO population* column gives its full range of lines.
- Three populations are kept apart throughout: the **PICO population** (this project's question), the **NICE-recommended population**, and the **trial population**.
- Terminated appraisals and appraisals still in development are recorded, because "not recommended" and "no recommendation" are different decision states.
- Sources: NICE technology appraisal documents, ClinicalTrials.gov records and the trial publications linked in each row. NICE recommendation text is quoted from the cited guidance and remains © NICE.

The CSV is generated from the workbook with [`code/export_landscape_csv.py`](code/export_landscape_csv.py), so changes can be reviewed line by line.

## Roadmap

1. ~~Clinical landscape (decision problem)~~ ✅
2. Framing decision and PICO v0.1
3. Scan of existing NMAs and NICE committee papers
4. Search strategy (public databases: PubMed/MEDLINE, Europe PMC, Cochrane CENTRAL, trial registries)
5. Pilot search and trial inventory
6. Feasibility review: network connectivity, effect modifiers, availability of line-specific results, proportional hazards
7. PICO v1.0 sign-off
8. Protocol frozen and registered **before** any data extraction or analysis
9. Data extraction, risk of bias (RoB 2), NMA, certainty assessment (CINeMA)
10. Economic feasibility gate, then cost-utility analysis if justified

Every methodological decision and the reason for it is recorded in a decision log. It will be published here once the protocol is complete and has been audited.

## Repository structure

```
data/landscape/   clinical landscape table (.xlsx and .csv)
docs/             PICO, protocol and decision log (to follow)
code/             scripts (R analysis code to follow, managed with renv)
outputs/          results (none yet)
```

## Use of AI tools

This project is designed, directed and executed by the author (Zoubayda Baoubbou). Scope, setting, population structure, comparator selection, and every inclusion and exclusion in the landscape table were the author's own judgements. They were made by reading the NICE guidance and the trial publications directly and by weighing their clinical and methodological relevance to the England decision problem.

AI assistance (Claude) supported specific tasks: retrieving sources, cross-checking trial registry records, suggesting draft wording and flagging inconsistencies for review. AI suggestions were treated as leads to check, not as evidence. The author accepted, corrected or rejected each one, and verified every entry against the cited primary sources before it was included.

## Licence

Code: MIT (see [`LICENSE`](LICENSE)). Original documentation and data compilation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Quoted third-party material (for example, NICE recommendation text) remains under its owners' terms.

## Author

[@zoubayda-b](https://github.com/zoubayda-b)
