# Contributions and AI use

The repository's single statement on who did what, including the use of AI tools. The paper carries the same content
in shorter form (sections "Author contributions" and "AI tools disclosure" of `manuscript/manuscript.md`). The
confirmations (public summary) are in `docs/FINAL_AUTHOR_CONFIRMATION.md`.

## Evidence used

| Kind | Source | What it can show |
| --- | --- | --- |
| Documented decision | `docs/decisions.md`; commit messages ("approved 13 Dec") | Which decisions the team made or approved, and which the AI tool made |
| Experimental record | `experiments/*/outputs/` (`nvidia_smi.txt`, `pip_freeze.txt`, stdout logs), `RESULTS.md`, `NOTE.md` | That each run happened on a Colab T4 GPU at a pinned commit and was committed unmodified; not who pressed Run |
| Reported by the team | Written instructions from the team's project account (held by Gulbahor), 13–15 Dec 2026 | Topic choice, author name, captain role, grade and school, supervisor's name and role |
| Repository history | `git log` (history not rewritten) | Every commit up to `0b41435` was made by the AI tool; commits `7ebf57c` and `e689288` (the completed confirmation form) were made from the author's GitHub account |
| Author confirmation | Form answers committed by the author on 15 Dec 2026 | Which team actions the author did personally; review of the manuscript; sole authorship; responsibility; licence decisions |
| Supervisor and guardian confirmation | Signed form held privately; answers reported by the team on 15 Dec 2026 | Supervisor's activities and consent to be named; parent/guardian consent |

The decision log names "the team" or the project account for every human action. The author's confirmation states
that the author did each of them personally (section A of the form). The supervisor's activities come from the
supervisor's own section of the signed form (section D).

## Contributors

| Contributor | Role | Basis |
| --- | --- | --- |
| Rustamjonov Mirafzal | Sole author; team captain; Angren specialized school | Reported by the team; confirmed by the author |
| Amanova Zulxumor | Supervisor | Supervisor's confirmation (sections D–E) |
| Other contributors | None | Author's confirmation (section B) |
| Claude (Anthropic) | AI tool used through Claude Code, 10–15 Dec 2026; not an author | Commit history, decision log |

## Who did what

| Activity | Human contribution (author) | Evidence | AI tool |
| --- | --- | --- | --- |
| Topic selection | Author chose the topic from a shortlist | Decision log; author's confirmation | Prepared the shortlist |
| Research question | Author set the focus (oʻ/gʻ variants), added Ö/Ğ as a condition, accepted Kletz et al. 2026 as prior work | Decision log; author's confirmation | Proposed and worded the question |
| Protocol and design | Author decided two pilot points (add C4/C5; balanced accuracy for V1) and approved protocol v1.1 and the Belebele redesign | Decision log; author's confirmation | Drafted protocol v1.0, v1.1 and §12 (v2.0) |
| Scientific decisions after 14 Dec | Author delegated the remaining choices | Decision log | Made them; rows marked "(Claude)", including the machine-labelling deviation |
| Datasets | Approved through the protocol | Decision log | Proposed, pinned and prepared TUMLU-mini and Belebele; wrote the conversion and checks |
| Model experiments | Author ran the Colab notebooks (pilot runs 1–3, main run) and supplied the outputs | Run records; author's confirmation | Wrote the notebooks and run scripts |
| Code changes before runs | Author approved each fix | Commit messages, decision log | Wrote the fixes |
| Apostrophe annotation | None; native-speaker validation not done | `VALIDATION.md` | Scripted corpus vote; review of 86 unattested site types (method `claude-review` in `experiments/annotation/*.csv`) |
| Statistical analysis | Author requested the reanalysis | Decision log | Designed, ran and documented all analyses (`analysis/`, `docs/reanalysis_plan.md`) |
| Figures and tables | None | Commit history | Generated all of them (`analysis/figures.py`, `analysis/tables.py`) |
| Results review and interpretation | Author reviewed the design, results, interpretation and limitations and requested corrections | Author's confirmation (section C) | Wrote `RESULTS.md` and the paper's interpretation |
| Literature | None recorded | None | Searched, read and verified all references (`docs/literature/`) |
| Manuscript | Author requested the paper, reviewed it and requested corrections | Author's confirmation (section C) | Drafted and revised all text, including the translations of version 1 |
| Supervision | Supervisor advised on the topic and question and reviewed the protocol, results and manuscript | Supervisor's confirmation (section D) | None |

## CRediT audit

| Role | Attribution | Basis |
| --- | --- | --- |
| Conceptualization | Author | Decision log; author's confirmation |
| Methodology | AI tool; author for two pilot decisions | Decision log; author's confirmation |
| Investigation | Author (running the experiments) | Run records; author's confirmation |
| Software | AI tool only | Commit history |
| Data curation | AI tool only | Commit history |
| Formal analysis | AI tool only | Commit history |
| Visualization | AI tool only | Commit history |
| Writing – original draft | AI tool only | Commit history |
| Writing – review & editing | Author; supervisor (review of the manuscript) | Confirmations (sections C, D) |
| Supervision | Supervisor | Supervisor's confirmation (section D) |
| Project administration | Author (approvals and requests) | Decision log; author's confirmation |

The AI tool is not listed as an author or CRediT contributor because it cannot take responsibility for the work; its
roles are stated in the AI disclosure instead.

## Responsibility and checking

The author has reviewed the paper and accepts responsibility for it (section F of
`docs/FINAL_AUTHOR_CONFIRMATION.md`). Every number in the manuscript is checked against the result files by
`analysis/verify_manuscript.py`, every reference was checked against its source, and all code, raw outputs and
decisions are public. The apostrophe labels are machine-made and have not been checked by a native speaker
(`experiments/annotation/VALIDATION.md`).
