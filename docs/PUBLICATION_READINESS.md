# Publication readiness (15 December 2026, paper version 2.0)

**Summary.** All technical, scientific and editorial work is finished and the author's confirmation has been applied.
Three human confirmations are still missing (section 2). Until they are given, do not merge to `main`, tag the release
or deposit on Zenodo. The paper is not ready for peer-reviewed submission (section 5).

## 1. Completed

- Experiment run and raw outputs committed unmodified (`experiments/belebele/outputs/run_d034ebb/`).
- Pre-registered analysis reproduced exactly; post-hoc reanalysis documented separately (`docs/reanalysis_plan.md`).
- Manuscript and supplement (Markdown sources and PDFs), five figures, generated tables.
- Every manuscript number checked against result files (73 claims); every reference verified against its source.
- Deviations from the protocol and all decisions recorded (`docs/decisions.md`); protocol text unchanged.
- Contribution statements limited to recorded evidence; AI disclosure in the paper and `docs/AI_USE.md`.
- Licensing audit (`docs/LICENSING_AUDIT.md`); README, `CITATION.cff`, changelog, requirements, Makefile, tests.
- Native-speaker validation kit prepared (`experiments/annotation/VALIDATION.md`), not yet used.

## 2. Approval status (form committed from the author's GitHub account, `e689288`, 15 Dec 2026)

| Item | Status |
| --- | --- |
| A. Author's personal contributions | Answered by the author; applied |
| B. Additional authors | Answered ("nobody"); applied |
| C. Review and approval for preprint | Answered "yes, subject to the required approvals"; applied |
| D. Supervisor's contribution | **Not confirmed.** Entered by the author, "subject to the supervisor personally verifying"; all six boxes ticked, including both specific activities and "none beyond being named", which contradict each other. No supervisor activity is stated in the paper |
| E. Supervisor's permission to be named | **Not confirmed.** Entered by the author, "to be personally confirmed and signed by the supervisor" |
| F1. Author's responsibility | Answered "yes"; applied |
| F2. Guardian consent (author is under 18) | **Not confirmed.** Entered by the author, "to be personally confirmed and signed by the parent or legal guardian" |
| G. Licences and copyright line | Answered; applied (rights-qualified notice in `LICENSE`) |
| Signatures and dates | **Missing** for the author, the supervisor and the guardian |

What closes the open items: the supervisor and the guardian each confirm their section themselves (for example by
signing a printed copy, or a message or commit from their own account), the supervisor ticks only the activities that
happened, and all three sign and date. The signed copy does not need to be public; record in the form only that it
exists and its date.

## 3. Technical verification (15 Dec 2026, this branch)

| Check | Result |
| --- | --- |
| Full pipeline `make reanalysis paper verify test original` | Exit 0, about 5 min on CPU |
| Pre-registered analysis | Identical to `summary.json` |
| Unit tests | 14 passed |
| Manuscript numbers | 73 checked, 0 failures |
| Regenerated tables, PNG figures, results | Byte-identical to committed files |
| PDFs | Manuscript 16 pages, supplement 5 pages, research-fair version 16 pages (same body as the manuscript); inspected visually |
| Consistency | Names, affiliation, supervisor, CRediT, AI disclosure and licence statements agree across manuscript, PDF, supplement, README, `CITATION.cff`, `docs/AI_USE.md`, `LICENSES.md` |
| Raw outputs, results, protocol | Unchanged since the run |
| Secrets and personal data | None found |

Details: `docs/qa_report.md`.

## 4. Preprint readiness

The paper, supplement, research-fair PDF, metadata and Zenodo draft package are complete. Release is blocked only by
the missing confirmations in section 2.

## 5. Peer-review readiness

Not ready. A reviewer would expect:

1. Native-speaker validation of the apostrophe labels (kit ready; needs two Uzbek speakers and an adjudicator).
2. Replication with at least two more models (needs a GPU; notebooks exist).
3. Confirmation that the post-hoc analyses do not change conclusions under the replication.

## 6. Steps before public release, in order

1. Supervisor and guardian confirm their sections; all three sign and date (section 2).
2. If the supervisor confirms specific activities, add them to "Author contributions" (CRediT: Supervision) and
   `docs/AI_USE.md`, then run `make paper verify test` and commit.
3. Merge `claude/project-thread-803wiv` into `main` through a pull request (the public `main` README is outdated until
   then) and tag `v2.0.0` with `docs/RELEASE_NOTES_v2.0.0.md` as the release text.
4. Create the Zenodo deposit from the prepared package (`zenodo/` next to the v2 PDFs in the project files), review
   the draft, and publish only with the author's explicit go-ahead. Add the DOI to `CITATION.cff` and the README after
   it is issued.
5. Submit `Rustamjonov_Mirafzal.pdf` (version 2.0) to the research fair by 3 January 2027.
