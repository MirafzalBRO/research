# Publication readiness (15 December 2026, paper version 2.0)

**Summary.** All technical, scientific and editorial work is finished. The paper is ready for a preprint once the
human approvals in section 2 are given. It is not ready for peer-reviewed submission (section 5).

## 1. Completed

- Experiment run and raw outputs committed unmodified (`experiments/belebele/outputs/run_d034ebb/`).
- Pre-registered analysis reproduced exactly; post-hoc reanalysis documented separately (`docs/reanalysis_plan.md`).
- Manuscript and supplement (Markdown sources and PDFs), five figures, generated tables.
- Every manuscript number checked against result files (73 claims); every reference verified against its source.
- Deviations from the protocol and all decisions recorded (`docs/decisions.md`); protocol text unchanged.
- Contribution statements limited to recorded evidence; AI disclosure in the paper and `docs/AI_USE.md`.
- Licensing audit (`docs/LICENSING_AUDIT.md`); README, `CITATION.cff`, changelog, requirements, Makefile, tests.
- Native-speaker validation kit prepared (`experiments/annotation/VALIDATION.md`), not yet used.

## 2. Outstanding human approvals (blocking release)

All are on one form: `docs/FINAL_AUTHOR_CONFIRMATION.md`.

| Item | Who |
| --- | --- |
| A. Author's personal contributions | Author |
| B. Additional authors or acknowledgements | Author |
| C. Manuscript review and approval for publication | Author |
| D. Supervisor's actual contribution | Supervisor |
| E. Permission to be named as supervisor | Supervisor |
| F. Acceptance of responsibility; guardian consent if the author is under 18 | Author (and guardian) |
| G. Licences and copyright holder line | Author |

## 3. Technical verification (15 Dec 2026, this branch)

| Check | Result |
| --- | --- |
| Full pipeline `make reanalysis paper verify test original` | Exit 0, about 5 min on CPU |
| Pre-registered analysis | Identical to `summary.json` |
| Unit tests | 14 passed |
| Manuscript numbers | 73 checked, 0 failures |
| Regenerated tables, PNG figures, results | Byte-identical to committed files |
| PDFs | Manuscript 16 pages, supplement 5 pages; inspected visually |
| Consistency | Names, affiliation, supervisor, CRediT, AI disclosure and licence statements agree across manuscript, PDF, supplement, README, `CITATION.cff`, `docs/AI_USE.md`, `LICENSES.md` |
| Raw outputs, results, protocol | Unchanged since the run |
| Secrets and personal data | None found |

Details: `docs/qa_report.md`.

## 4. Preprint readiness

Ready after the form is complete. The paper states its limitations openly (one model, one task, machine-made labels,
post-hoc analyses marked as such), which is acceptable for a preprint.

## 5. Peer-review readiness

Not ready. A reviewer would expect:

1. Native-speaker validation of the apostrophe labels (kit ready; needs two Uzbek speakers and an adjudicator).
2. Replication with at least two more models (needs a GPU; notebooks exist).
3. Confirmation that the post-hoc analyses do not change conclusions under the replication.

## 6. Steps before public release, in order

1. Author and supervisor complete `docs/FINAL_AUTHOR_CONFIRMATION.md`.
2. Update the author contribution statement and `docs/AI_USE.md` from the answers, delete the "Pending confirmation"
   paragraph, apply any licence change, then run `make paper verify test` and commit.
3. Author reads the rebuilt PDF once more.
4. Merge branch `claude/project-thread-803wiv` into `main` through a pull request. Until then the public `main` branch
   shows the old README ("experiment not started").
5. Tag the release `v2.0.0` on GitHub.
6. Post the preprint (for example Zenodo, which issues a DOI; arXiv needs an endorser for a first submission). Add the
   DOI to `CITATION.cff` and the README only after it is issued.
7. Mark older copies as superseded: the competition PDFs in `final/` and the version 1 paper drafts are version 1.
   Rebuild the competition version from version 2.0 if it should be entered.
