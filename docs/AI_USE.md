# AI use and contributions

This is the repository's single statement on the use of AI tools. The paper carries a shorter version (sections
"Author contributions" and "AI tools disclosure" of `manuscript/manuscript.md`). Other files refer here rather than
repeat it.

## Tool

Claude (Anthropic), used through Claude Code with access to this repository, 10–15 December 2026. The model is not an
author. All commits in this repository were made by the AI tool; the commit history and `docs/decisions.md` are the
provenance record and have not been rewritten.

## Who did what

"Team" means the student team and the person who gave instructions on its behalf; their requests and approvals are
recorded in `docs/decisions.md` (under the name Gulbahor).

| Activity | Team | AI tool |
| --- | --- | --- |
| Topic and research question | Chose the topic from a shortlist; set the primary focus (oʻ/gʻ variants) and the Ö/Ğ condition; accepted Kletz et al. 2026 as prior work | Proposed the shortlist and the research question |
| Literature search and verification | — | Searched, read and verified all references (`docs/literature/`) |
| Protocol v1.0 and v1.1 (`docs/proposal.md` §1–§11) | Requested or approved each amendment (balanced accuracy for V1, adding C4/C5 to the pilot) | Drafted the protocol and amendments |
| Protocol v2.0 (§12) and later design choices | Approved the Belebele redesign; delegated the remaining choices (14 Dec) | Made and recorded those choices; rows marked "(Claude)" in `docs/decisions.md` |
| Experiment and analysis code | Approved code fixes before pilot reruns | Wrote all code and tests |
| Model inference | Ran the Colab notebooks on a T4 GPU (pilot runs 1–3, main run) and supplied the unmodified outputs | — |
| Apostrophe labelling | — (native-speaker validation not yet done) | Corpus vote from Uzbek Wikipedia (scripted) and review of the 86 unattested site types; the method strings `claude-review` in `experiments/annotation/*.csv` mark these labels |
| Statistical analysis and post-hoc reanalysis | Requested the reanalysis for publication | Designed, ran and documented it (`analysis/`, `docs/reanalysis_plan.md`) |
| Figures, tables, manuscript, supplement, translations of v1 | Requested the paper; supplied the author's name and school (the supervisor's role is unconfirmed) | Drafted and edited all text and produced all figures |
| Repository documentation | Requested this consolidation | Wrote it |

## Responsibility and checking

The author is responsible for the content of the paper. Every number in the manuscript is checked against the result
files by `analysis/verify_manuscript.py`, every reference was checked against its source, and all code, raw outputs and
decisions are public. The apostrophe labels are machine-made and have not been checked by a native speaker
(`experiments/annotation/VALIDATION.md`).

## To be confirmed by the team before submission

The table lists only contributions recorded in this repository. The author should add any further work actually
done (for example reading and revising the manuscript), and the team should state the supervisor's role. Nothing
should be added that did not happen.
