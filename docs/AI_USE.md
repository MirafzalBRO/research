# Contributions and AI use

The repository's single statement on who did what, including the use of AI tools. The paper carries the same content
in shorter form (sections "Author contributions" and "AI tools disclosure" of `manuscript/manuscript.md`). Open
personal confirmations are in `docs/FINAL_AUTHOR_CONFIRMATION.md`.

## Evidence used

| Kind | Source | What it can show |
| --- | --- | --- |
| Documented decision | `docs/decisions.md`; commit messages ("approved 13 Dec") | Which decisions the team made or approved, and which the AI tool made |
| Experimental record | `experiments/*/outputs/` (`nvidia_smi.txt`, `pip_freeze.txt`, stdout logs), `RESULTS.md`, `NOTE.md` | That each run happened on a Colab T4 GPU at a pinned commit and was committed unmodified; not who pressed Run |
| Reported by the team | Written instructions from the team's project account (held by Gulbahor), 13–15 Dec 2026 | Topic choice, author name, captain role, grade and school, supervisor's name and role |
| Repository history | `git log` (every commit authored by the AI tool; history not rewritten) | That all files were written by the AI tool; no human edit is recorded |

The records name "the team" or the project account for every human action. None names Rustamjonov Mirafzal or Amanova
Zulxumor as the person who did a specific task.

## Contributors

| Contributor | Role | Basis |
| --- | --- | --- |
| Rustamjonov Mirafzal | Sole author; team captain; 11th grade, Angren specialized school | Reported by the team |
| Amanova Zulxumor | Named as supervisor | Reported by the team; no activity recorded |
| Other team members | None named | No record |
| Claude (Anthropic) | AI tool used through Claude Code, 10–15 Dec 2026; not an author | Commit history, decision log |

## Who did what

| Activity | Human contribution | Evidence | AI tool |
| --- | --- | --- | --- |
| Topic selection | Team chose the topic from a shortlist | Reported; decision log | Prepared the shortlist |
| Research question | Team set the focus (oʻ/gʻ variants), added Ö/Ğ as a condition, accepted Kletz et al. 2026 as prior work | Reported; decision log | Proposed and worded the question |
| Protocol and design | Team decided two pilot points (add C4/C5; balanced accuracy for V1) and approved protocol v1.1 and the Belebele redesign | Decision log ("Gulbahor") | Drafted protocol v1.0, v1.1 and §12 (v2.0) |
| Scientific decisions after 14 Dec | Team delegated the remaining choices | Decision log | Made them; rows marked "(Claude)", including the machine-labelling deviation |
| Datasets | Approved through the protocol | Decision log | Proposed, pinned and prepared TUMLU-mini and Belebele; wrote the conversion and checks |
| Model experiments | Team ran the Colab notebooks (pilot runs 1–3, main run) and supplied the outputs | Run records; reported | Wrote the notebooks and run scripts |
| Code changes before runs | Team approved each fix | Commit messages, decision log | Wrote the fixes |
| Apostrophe annotation | None; native-speaker validation not done | `VALIDATION.md` | Scripted corpus vote; review of 86 unattested site types (method `claude-review` in `experiments/annotation/*.csv`) |
| Statistical analysis | Team requested the reanalysis | Decision log | Designed, ran and documented all analyses (`analysis/`, `docs/reanalysis_plan.md`) |
| Figures and tables | None | Commit history | Generated all of them (`analysis/figures.py`, `analysis/tables.py`) |
| Results review and interpretation | Not recorded | None | Wrote `RESULTS.md` and the paper's interpretation |
| Literature | None recorded | None | Searched, read and verified all references (`docs/literature/`) |
| Manuscript | Team requested the paper and its finalisation; no human revision recorded | Commit history | Drafted and revised all text, including the translations of version 1 |
| Supervision | Not recorded | None | None |

## CRediT audit

| Role | Attribution | Basis |
| --- | --- | --- |
| Conceptualization | Study team | Decision log; reported |
| Methodology | AI tool; study team for two pilot decisions | Decision log |
| Investigation | Study team (running the experiments) | Run records; reported |
| Software | AI tool only | Commit history |
| Data curation | AI tool only | Commit history |
| Formal analysis | AI tool only | Commit history |
| Visualization | AI tool only | Commit history |
| Writing – original draft | AI tool only | Commit history |
| Writing – review & editing | Not assigned; no human revision recorded | Pending confirmation |
| Supervision | Not assigned; no activity recorded | Pending confirmation |
| Project administration | Study team (approvals and requests) | Decision log |

The AI tool is not listed as an author or CRediT contributor because it cannot take responsibility for the work; its
roles are stated in the AI disclosure instead. Team-level roles are not attributed to an individual until confirmed.

## Responsibility and checking

Responsibility for the paper rests with the author once the author has confirmed it (item 5 of
`docs/FINAL_AUTHOR_CONFIRMATION.md`). Every number in the manuscript is checked against the result files by
`analysis/verify_manuscript.py`, every reference was checked against its source, and all code, raw outputs and
decisions are public. The apostrophe labels are machine-made and have not been checked by a native speaker
(`experiments/annotation/VALIDATION.md`).
