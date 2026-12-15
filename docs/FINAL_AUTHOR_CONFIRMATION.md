# Final author confirmation

Facts that the repository cannot establish and that must be confirmed in writing before the paper is published.
Everything else in the contribution and AI statements is based on records (`docs/AI_USE.md`). Evidence examined for
every item: `docs/decisions.md`, the full commit history, `experiments/*/outputs/` and their `NOTE.md`/`RESULTS.md`,
`docs/AI_USE.md`, `manuscript/manuscript.md`, `CITATION.cff`, and the team's written instructions to the AI tool
(13–15 Dec 2026).

When an item is answered, record the answer and date below it, update the "Author contributions" section of the paper
and `docs/AI_USE.md` to match, delete the "Pending confirmation" paragraph from the paper and rebuild (`make paper`).

## 1. The author's own contributions

- **Question:** Which of these team contributions did Rustamjonov Mirafzal make personally: choosing the topic and its
  focus; deciding the two pilot points (C4/C5, balanced accuracy); approving protocol v1.1, the redesign and the code
  fixes; running the Colab notebooks?
- **Why unresolved:** the decision log and commit messages record these actions for "the team" or under the name of the
  project account holder (Gulbahor), never under the author's name. Run records show where and when a run happened, not
  who started it.
- **Needed:** for each activity, "done by the author", "done by [name]" or "done jointly".

## 2. Other contributors

- **Question:** Did anyone besides the author take part (another team member, or the project account holder), and
  should they be named as a co-author or in acknowledgements?
- **Why unresolved:** the records name no team member other than the author; the account holder's relation to the team
  is not recorded.
- **Needed:** names and roles, or "nobody else".

## 3. Review and revision of the manuscript

- **Question:** Did the author read, check or revise the results or the manuscript, and which parts?
- **Why unresolved:** every commit was made by the AI tool; no human edit or review is recorded.
- **Needed:** a short description. If yes, the paper will credit Writing – review & editing; if no, it stays unassigned.

## 4. Supervisor's role

- **Question:** What did Amanova Zulxumor do (for example advice on the topic, review of the protocol, review of the
  manuscript, or nothing beyond being named)?
- **Why unresolved:** the only record is the team's statement of the name and the title "supervisor"; no supervisory
  activity appears in any decision, commit or run record.
- **Needed:** the activities, stated or confirmed by the supervisor. Only then can the CRediT role Supervision be
  assigned.

## 5. Supervisor's consent

- **Question:** Does Amanova Zulxumor agree to be named in the paper and repository, in the form used there?
- **Why unresolved:** no record of consent.
- **Needed:** yes or no, from the supervisor.

## 6. Author's approval and responsibility

- **Question:** Has the author read version 2.0 of the paper (`manuscript/build/manuscript.pdf`), including the AI
  disclosure and the limitations, and does the author approve it for publication and accept responsibility for it?
- **Why unresolved:** no record of the author reading or approving the final text.
- **Needed:** a dated yes from the author. If the author is under 18, the preprint server may also require consent
  from a parent or guardian.

## 7. Licences

- **Question:** Does the team accept the proposed licences: MIT for code; CC BY 4.0 for the paper, figures,
  documentation and model outputs; CC BY-SA 4.0 for files containing Belebele text?
- **Why unresolved:** proposed on 15 Dec 2026 (`docs/decisions.md`, `LICENSES.md`) and not yet confirmed. The
  Belebele condition (CC BY-SA) is required by the dataset; the rest is the team's choice.
- **Needed:** yes, or the licences to use instead.

## Not authorship items (do not block a preprint)

These are research steps that need people or hardware, and are already stated as limitations in the paper:
native-speaker validation of the apostrophe labels (`experiments/annotation/VALIDATION.md`), replication with further
models on a GPU, and reading the full Gorgona AI report (the paper cites only its press coverage).
