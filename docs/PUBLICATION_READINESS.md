# Publication readiness (15 December 2026, paper version 2.0)

**Summary.** All technical, scientific and editorial work is finished and all required approvals were obtained on
15 Dec 2026. Version 2.0 is released on GitHub as `v2.0.0`. The Zenodo deposit is prepared and awaits the author's
explicit authorization to publish. The paper is not ready for peer-reviewed submission (section 5).

## 1. Completed

- Experiment run and raw outputs committed unmodified (`experiments/belebele/outputs/run_d034ebb/`).
- Pre-registered analysis reproduced exactly; post-hoc reanalysis documented separately (`docs/reanalysis_plan.md`).
- Manuscript and supplement (Markdown sources and PDFs), five figures, generated tables.
- Every manuscript number checked against result files (73 claims); every reference verified against its source.
- Deviations from the protocol and all decisions recorded (`docs/decisions.md`); protocol text unchanged.
- Contribution statements limited to recorded evidence; AI disclosure in the paper and `docs/AI_USE.md`.
- Licensing audit (`docs/LICENSING_AUDIT.md`); README, `CITATION.cff`, changelog, requirements, Makefile, tests.
- Native-speaker validation kit prepared (`experiments/annotation/VALIDATION.md`), not yet used.

## 2. Approval status

| Item | Status |
| --- | --- |
| A–C, F1, G (author) | Obtained; answers committed by the author (`e689288`) |
| D–E (supervisor) | Obtained; reported by the team, signed |
| F2 (parent/guardian consent) | Obtained; reported by the team, signed |
| Signatures and dates | Signed by all three on 15 Dec 2026; original held privately |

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

Ready. Only the author's authorization to publish on Zenodo remains.

## 5. Peer-review readiness

Not ready. A reviewer would expect:

1. Native-speaker validation of the apostrophe labels (kit ready; needs two Uzbek speakers and an adjudicator).
2. Replication with at least two more models (needs a GPU; notebooks exist).
3. Confirmation that the post-hoc analyses do not change conclusions under the replication.

## 6. Remaining steps

1. Author authorizes publication; then create the Zenodo record from the prepared package, review the draft and publish
   (this mints a permanent DOI).
2. Add the DOI to `CITATION.cff` and the README.
3. Submit `Rustamjonov_Mirafzal.pdf` (version 2.0) to the research fair by 3 January 2027.
