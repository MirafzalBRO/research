# Does the apostrophe matter? Uzbek oʻ/gʻ spelling and the answers of a large language model

Research code, data provenance, raw outputs and paper for a controlled experiment on whether the character used for the
Uzbek letters oʻ and gʻ (ʻ ‘ ' ` ʼ, a mixture, or the 2026-alphabet letters Ö/Ğ) changes the answers of
Qwen2.5-7B-Instruct on the Uzbek Belebele reading-comprehension benchmark.

**Paper (version 2.0, preprint, not peer reviewed; release `v2.0.0`):** [`manuscript/manuscript.md`](manuscript/manuscript.md) ·
PDF: [`manuscript/build/manuscript.pdf`](manuscript/build/manuscript.pdf) ·
supplement: [`manuscript/build/supplement.pdf`](manuscript/build/supplement.pdf) ·
research-fair version: [`manuscript/build/competition.pdf`](manuscript/build/competition.pdf) ·
Russian: [`paper_ru.pdf`](manuscript/build/paper_ru.pdf) · Uzbek: [`paper_uz.pdf`](manuscript/build/paper_uz.pdf)
(translations of version 2.0; sources in `manuscript/translations/`, build with `make translations`)

## Main findings (one model, one benchmark)

- No apostrophe variant reduced accuracy (changes +0.6 to +1.0 points vs the official ʻ; no test significant after
  passage-aware adjustment and Holm correction). All five variants are non-inferior with the pre-registered 2-point
  margin; two-sided equivalence is not established after multiplicity correction.
- Apostrophe variants changed 4.7–6.6% of answers, no more than a meaning-neutral control (7.8%).
- The size of the tokenization change did not predict which answers changed.
- Ö/Ğ did not change accuracy but changed 13.2% of answers, 5.4 points more than the control.
- Closest prior work: Yoldoshxojayev (2026), an independent, unpublished study on the same benchmark with six models.

## Repository layout

| Path | Contents |
| --- | --- |
| `docs/proposal.md` | Pre-registered protocol (v1.0–v1.1 for the pilot, §12 = v2.0 for the main study). Unchanged since the run |
| `docs/decisions.md` | Decision log, including every deviation and who made each decision |
| `docs/AI_USE.md` | Contributions (CRediT audit) and AI-use disclosure |
| `docs/FINAL_AUTHOR_CONFIRMATION.md` | Public summary of the signed author, supervisor and guardian confirmations |
| `docs/LICENSING_AUDIT.md` | Licence of every component and third-party restrictions |
| `docs/PUBLICATION_READINESS.md` | What is done, what needs human approval, and the release steps |
| `docs/reanalysis_plan.md` | Post-hoc reanalysis for paper v2.0: what changed and why |
| `docs/literature/` | Literature review and reference verification records |
| `experiments/pilot/` | TUMLU-mini pilot (failed its pre-registered validity gate; NO-GO), code, tests, raw outputs of runs 1–3 |
| `experiments/belebele/` | Main study: code, Colab notebook, tests, **raw outputs** `outputs/run_d034ebb/` (unmodified upload), `RESULTS.md` |
| `experiments/annotation/` | Apostrophe-site extraction, machine labels, native-speaker sheets, validation kit (`VALIDATION.md`) |
| `analysis/` | Reanalysis (CPU): tokenization audit, statistics, annotation audit, figures, tables, manuscript number check |
| `analysis/results/` | Machine-readable results of the reanalysis |
| `manuscript/` | Paper and supplement sources (Markdown), generated tables and figures, build script, built PDFs |
| `CHANGELOG.md` | Research changelog |

## Reproducing the analysis (CPU, about 5 minutes)

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-analysis.txt
make inputs        # downloads the pinned Belebele file and Qwen tokenizer into data/ (not redistributed)
make original      # re-runs the pre-registered analysis; checks it is identical to summary.json
make reanalysis    # tokenization audit, annotation audit, statistics, figures, tables
make test          # unit tests
make paper         # needs pandoc, Node.js and the playwright npm package (Chromium)
make verify        # checks 73 numbers in the paper text against analysis/results/
```

Inputs are pinned by revision and SHA-256: Belebele `facebook/belebele` `uzn_Latn` @ `c8e56b6f` (CC BY-SA 4.0);
Qwen2.5-7B-Instruct @ `a09a3545` (Apache-2.0); Uzbek Wikipedia `wikimedia/wikipedia` 20231101.uz @ `b04c8d1c` (only to
re-create the machine labels: `python analysis/fetch_inputs.py --wikipedia`, then
`python experiments/annotation/machine_labels.py --wiki data/wikipedia/uz.parquet --out /tmp/labels`).

## Re-running the experiment (GPU)

The model run is not needed to reproduce the paper: every analysis uses the recorded outputs, and the reanalysis
verifies that the recorded inputs are exactly those produced by the code. To repeat it, open
`experiments/belebele/belebele_colab.ipynb` in Google Colab with a T4 GPU (about 1.5 h; `requirements-gpu.txt` lists
the recorded versions). It writes a new output folder; compare it with `outputs/run_d034ebb/`. 4-bit inference on other
GPUs or library versions may produce slightly different probabilities.

## Status and outstanding work

- Native-speaker validation of the machine-labelled apostrophe positions: **not done**; prepared in
  `experiments/annotation/VALIDATION.md`.
- Only one model was tested. Replication with other models needs a GPU.
- Required approvals (author, supervisor, parent/guardian; licences) obtained on 15 Dec 2026; public summary in
  `docs/FINAL_AUTHOR_CONFIRMATION.md`, signed original held privately.

## Ethics, licences and citation

No human participants and no personal data. Licences (approved by the author; audit in `docs/LICENSING_AUDIT.md`):
code MIT (`LICENSE`). Paper, figures, documentation and model outputs:
CC BY 4.0. Files that contain Belebele text (annotation sheets and site lists): CC BY-SA 4.0, as the dataset licence
requires. Details: `LICENSES.md`. Belebele itself and the model weights are not redistributed. To cite, see
`CITATION.cff`.

## Contributions and AI use

An AI tool (Claude, Anthropic) carried out the literature search, drafted the protocol, wrote the code, labelled the
apostrophe positions, ran the analyses, generated the figures and tables, and drafted the paper. The author chose the topic,
made or approved the protocol decisions, ran the model experiments and reviewed the results and the paper. The AI tool is not
an author. Evidence for each role: `docs/AI_USE.md`.
