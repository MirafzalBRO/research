# Contributions and AI use

This is the repository's single statement on who did what, including the use of AI tools. The paper carries the same
content in shorter form (sections "Author contributions" and "AI tools disclosure" of `manuscript/manuscript.md`).
Other files refer here rather than repeat it.

## Sources of evidence

Only the following records were used; nothing is attributed without one of them.

- `docs/decisions.md`: every decision, with who made or approved it.
- The commit history (all commits were made by the AI tool; it has not been rewritten).
- `experiments/*/outputs/` and `RESULTS.md`: run dates, hardware and the note that outputs are unmodified uploads.
- The team's written instructions to the AI tool, given through the team's project account (held by Gulbahor). The
  author's name and school and the supervisor's name and role come from these instructions (15 Dec 2026).

For most human actions the records name the study team or the project account, not an individual. Such actions are
listed below as the team's and appear under "To confirm before submission".

## Contributors

| Contributor | Role in the study |
| --- | --- |
| Rustamjonov Mirafzal | Author and team captain, Angren specialized school |
| Amanova Zulxumor | Supervisor (named by the team; activities not recorded) |
| Other team members | None named in the records |
| Claude (Anthropic) | AI tool used through Claude Code, 10–15 December 2026. Not an author |

## Who did what

| Activity | Human (recorded) | AI tool |
| --- | --- | --- |
| Research topic selection | Team chose the topic from a shortlist | Prepared the shortlist |
| Research question | Team set the primary focus (oʻ/gʻ variants), added Ö/Ğ as a condition, accepted Kletz et al. 2026 as prior work | Proposed the question and its wording |
| Experimental design and protocol | Team decided two pilot questions (add C4/C5; keep the V1 threshold) and approved protocol v1.1, the pilot run and the code fixes | Drafted protocol v1.0, v1.1 and all of §12 (v2.0) |
| Scientific decisions after the pilot | Team approved the Belebele redesign and delegated the remaining choices (14 Dec) | Made those choices, including the machine-labelling deviation; rows marked "(Claude)" in `docs/decisions.md` |
| Dataset selection and preparation | Approved through the protocol | Proposed TUMLU-mini and Belebele, pinned versions, wrote the conversion and checks |
| Model experiments | Team ran the Colab notebooks on a T4 GPU (pilot runs 1–3, main run) and supplied the outputs unmodified | Wrote the notebooks and run scripts |
| Apostrophe labelling | None (native-speaker validation not done) | Scripted corpus vote; review of the 86 unattested site types (method `claude-review` in `experiments/annotation/*.csv`) |
| Statistical analysis, reanalysis, figures | Team requested the reanalysis for publication | Designed, ran and documented all analyses (`analysis/`, `docs/reanalysis_plan.md`) |
| Reviewing and interpreting results | Not recorded | Wrote the interpretation in `RESULTS.md` and the paper |
| Literature search and verification | None recorded | Searched, read and verified all references (`docs/literature/`) |
| Manuscript writing and revision | Team requested the paper and its finalisation; revision by a person not recorded | Drafted and revised all text, including the translations of version 1 |
| Supervision | Not recorded | None |

In CRediT terms, the roles Software, Data curation, Formal analysis, Visualization and Writing – original draft were
carried out by the AI tool, and no human contributor is credited with them. The AI tool is not listed as an author or
contributor because it cannot take responsibility for the work.

## Responsibility and checking

The author takes responsibility for the content of the paper. Every number in the manuscript is checked against the
result files by `analysis/verify_manuscript.py`, every reference was checked against its source, and all code, raw
outputs and decisions are public. The apostrophe labels are machine-made and have not been checked by a native speaker
(`experiments/annotation/VALIDATION.md`).

## To confirm before submission

The author and supervisor must confirm these facts. The paper's contribution statement marks the same items.

1. Which of the team actions above Rustamjonov Mirafzal did personally: choosing the topic and focus, deciding and
   approving the protocol amendments, approving the redesign, and running the Colab notebooks.
2. Whether anyone else did any of those actions (another team member, or the holder of the project account); if so,
   that person's name and role.
3. Whether the author read, checked or revised the results and the manuscript, and which parts.
4. What the supervisor did (for example advice on the topic, review of the protocol or manuscript, or nothing beyond
   being named), and that Amanova Zulxumor agrees to be named.
5. That the author has read the final paper and accepts responsibility for it.

Nothing should be added that did not happen. Once confirmed, replace the marked text in the paper and in this section.
