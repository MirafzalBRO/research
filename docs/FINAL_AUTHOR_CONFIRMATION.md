# Final author confirmation

Fill in every **Answer** field, sign and date at the end. Only the named person may answer each section. Everything
not asked here is already established by the records (see `docs/AI_USE.md`, which lists the evidence examined:
`docs/decisions.md`, the commit history, the run records in `experiments/*/outputs/`, and the team's written
instructions of 13–15 Dec 2026).

Why these questions remain: the records attribute every human action to "the team" or to the project account
(Gulbahor), never to a named person, and they contain no record of supervision, consent or approval.

## A. Author's personal contributions (answered by Rustamjonov Mirafzal)

For each activity, write **me**, **me with [name]**, **[name]** or **nobody**.

| Activity (recorded for the team) | Answer |
| --- | --- |
| Chose the research topic | |
| Set the focus (oʻ/gʻ variants, Ö/Ğ as an extra condition) | |
| Decided the two pilot points (add C4/C5; balanced accuracy for V1) | |
| Approved protocol v1.1, the code fixes and the Belebele redesign | |
| Ran the Colab notebooks (pilot runs 1–3, main run) | |
| Requested the reanalysis and the final paper | |

## B. Additional authors (answered by the author)

Should anyone else be an author or be thanked in the acknowledgements (another team member, the project account
holder, others)?

**Answer** (names and roles, or "nobody"):

## C. Manuscript review and approval (answered by the author)

1. Did you read and check the results and the paper? Which parts did you change or ask to change?
   **Answer:**
2. Do you approve `manuscript/build/manuscript.pdf` (version 2.0, including the AI disclosure and the limitations)
   for publication as a preprint? **Answer (yes/no):**

## D. Supervisor's actual contribution (answered by Amanova Zulxumor)

What did you do for this project? Tick or describe; leave blank what did not happen.

- [ ] Advice on the topic or research question
- [ ] Review of the protocol
- [ ] Review of the results
- [ ] Review of the manuscript
- [ ] Other: 
- [ ] None beyond being named as supervisor

## E. Supervisor's permission to be named (answered by Amanova Zulxumor)

Do you agree to be named as "Supervisor: Amanova Zulxumor" in the paper and the repository?

**Answer (yes/no, or the wording you prefer):**

## F. Author responsibility and guardian consent

1. Author: I accept responsibility for the content of the paper. **Answer (yes/no):**
2. Is the author under 18? **Answer:** If yes, a parent or guardian consents to publication under the author's name:
   **Name and answer:**

## G. Licensing approval (answered by the author)

Proposal and reasons: `docs/LICENSING_AUDIT.md`. MIT for code; CC BY 4.0 for paper, figures, documentation, outputs
and results; CC BY-SA 4.0 for the annotation files (required by the dataset).

1. Approve these licences? **Answer (yes, or the licences to use instead):**
2. Copyright holder line in `LICENSE` ("Rustamjonov Mirafzal"), keep or change? **Answer:**

## Signature

Author: ______________________  Date: __________

Supervisor (sections D–E): ______________________  Date: __________

## After this form is complete

Update "Author contributions" in `manuscript/manuscript.md` and the tables in `docs/AI_USE.md` from sections A–D,
delete the "Pending confirmation" paragraph, apply any licence change, run `make paper verify test`, and commit. Steps
for release: `docs/PUBLICATION_READINESS.md`.
