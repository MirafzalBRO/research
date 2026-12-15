# v2.0.0 (15 December 2026)

Preprint version 2.0 of "Does the apostrophe matter? Uzbek oʻ/gʻ spelling and the answers of a large language model"
by Rustamjonov Mirafzal (supervisor: Amanova Zulxumor).

- Paper, supplement and research-fair version: `manuscript/build/manuscript.pdf`, `supplement.pdf`, `competition.pdf`.
- Post-hoc reanalysis of the recorded outputs (passage-aware tests, equivalence and non-inferiority, tokenization on
  the complete model input). No pre-registered conclusion changed; one wording error from version 1 corrected (C5 keeps
  token count and boundaries but changes token identity). Details: `CHANGELOG.md`, `docs/reanalysis_plan.md`.
- Contribution statements confirmed by the author and supervisor (`docs/FINAL_AUTHOR_CONFIRMATION.md`); AI-use
  disclosure: `docs/AI_USE.md`.
- Licences: code MIT; paper, figures, documentation and outputs CC BY 4.0; annotation files CC BY-SA 4.0
  (`LICENSES.md`).
- Reproduce: `make inputs reanalysis paper verify test original` (CPU, about 5 minutes).

Known limitations: one model; machine-made apostrophe labels without native-speaker validation; post-hoc analyses
marked as such.
