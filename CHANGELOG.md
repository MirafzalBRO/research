# Research changelog

Dates are in 2026. Commit hashes refer to this repository. Full reasoning for every decision: `docs/decisions.md`.

## v2.0 — 15 Dec: reanalysis and publication package

Post hoc; documented in `docs/reanalysis_plan.md`. No model inference repeated; raw outputs untouched.

- **Corrected:** paper v1 said C5 (ʼ) "gives exactly the same tokens as C1". C5 keeps token count and boundaries but
  changes token identity in every question with oʻ/gʻ.
- **Corrected:** paper v1 printed the ASCII apostrophe (C3) and the TUMLU-mini mark ‘ as typographic ’ (smart quotes).
- **Added:** tokenization measures on the complete chat-template input; recorded input lengths and field-level measures
  reproduced exactly (`analysis/tokenization_audit.py`).
- **Revised inference:** cluster-adjusted McNemar (Durkalski et al. 2003) and passage sign-flip tests in the
  pre-registered Holm family; passage-cluster CI for balanced accuracy. No conclusion changed.
- **Added:** equivalence (TOST) and non-inferiority with the pre-registered ±2-point margin; flip rate vs control tests;
  GEE and collinearity checks for H1; explicit Holm families F1–F4.
- **Added:** annotation audit (counts re-derived; machine labels reproduced exactly from Wikipedia) and a stratified
  native-speaker validation kit (not yet used).
- **Added:** literature verification pass (24 cited references checked; 9 added, preprint status updated).
- **Added:** single contribution and AI-use statement (`docs/AI_USE.md`) with an evidence-based CRediT author
  contribution statement in the paper (team-level roles only; no role assigned without a record) and
  `docs/FINAL_AUTHOR_CONFIRMATION.md` (a form to complete), `docs/LICENSING_AUDIT.md` and
  `docs/PUBLICATION_READINESS.md`.
- **Applied:** signed confirmations of the author, supervisor and parent/guardian (public summary only); supervisor
  credited with Supervision and Writing – review & editing; author's contributions, review, responsibility, licences;
  rights-qualified copyright notice; research-fair PDF built from v2.0 (`manuscript/build/competition.pdf`).
- **Added:** Russian and Uzbek translations of paper v2.0 (paper and research-fair versions), with number and
  Uzbek-spelling checks (`manuscript/translations/`).
- **Added:** paper v2.0 and supplement (Markdown sources, generated tables, five figures, PDF), number verification
  script, README, licences, CITATION.cff, requirements, Makefile, unit tests for the statistics.

## v1.1 — 15 Dec: prior work found (`1ef5b89`)

- R21 (Yoldoshxojayev 2026) added as closest prior work; novelty claim removed from the paper.

## v1.0 — 15 Dec: main study (`d034ebb`, `6e3be96`, `c9cf4d0`)

- Belebele run with Qwen2.5-7B-Instruct, 7,300 forward passes; gates and V1 passed; H1–H3 not supported; null-result
  plan met. Robustness bound corrected to 0.12 points (`c9cf4d0`).

## 14 Dec: pilot NO-GO and redesign (`3598f50`, `7f25af5`, `d034ebb`)

- Pilot run 3 failed the pre-registered validity gate for both models; protocol §12 (v2.0) written before any Belebele
  inference; machine labelling of apostrophe sites replaces native-speaker annotation (recorded deviation).

## 13 Dec: protocol and pilot preparation (`d504c68` … `93226c1`)

- Topic, protocol v1.0 and v1.1 amendments (balanced accuracy for V1, N selection, NF exclusions), pilot code.
