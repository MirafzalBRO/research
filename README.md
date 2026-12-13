# Uzbek apostrophe variants and LLM answers

Student research project for a science fair in Uzbekistan (category 5: Informatics, AI, robotics).
Submission deadline: 3 January 2027. Fair: 9–10 January 2027.

## Research question

When only the character used in Uzbek oʻ and gʻ changes (ʻ, ‘, ', `, ʼ, mixed), or the letters are
written with the officially adopted Ö/Ğ forms, does a large language model change its answer to the
same multiple-choice question? Does the size of the change follow the extra tokens each spelling creates?

Full proposal: [docs/proposal.md](docs/proposal.md)

## Status

- Literature investigation: done (see `docs/literature/`)
- Experimental protocol: fixed (v1.0, `docs/proposal.md`); remaining checks in [docs/decisions.md](docs/decisions.md)
- Experiment: **not started**. No data has been collected and no models have been run.

## Repository layout

| Path | Contents |
| --- | --- |
| `docs/proposal.md` | Research question, hypotheses, conditions, datasets, models, measures, controls |
| `docs/literature/review.md` | Evidence comparison and gap check |
| `docs/literature/references.md` | Every reference, with how it was verified |
| `docs/decisions.md` | Decision log and decisions still open |
| `experiments/` | Empty until the pilot is approved |

## Ethics and data

The study uses public benchmark datasets and AI models only. It involves no human participants,
no surveys and no personal data. Do not commit credentials, API keys or any participant data.
