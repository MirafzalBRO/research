# Decision log

## Decisions made

| Date | Decision | Reason |
| --- | --- | --- |
| 2026-12-10 | Topic: how Uzbek spelling and script variation affect AI tokenization and accuracy (shortlist "Idea 1") | Fits team interests, public data, free tools, no human subjects |
| 2026-12-13 | Do not study token cost alone | Already measured by Gorgona AI 2026 [R3]; cross-language tokens-vs-accuracy already studied [R2] |
| 2026-12-13 | Primary focus: oʻ/gʻ apostrophe and orthographic variants and their effect on model answers | Only gap with no prior study found |
| 2026-12-13 | Include Ö/Ğ (officially adopted forms) as an additional condition, not a separate research question | Keeps one focused question; timely after the October 2026 alphabet law [R15] |
| 2026-12-13 | Treat Kletz et al. 2026 [R11] as relevant prior work and compare against it | Closest study on script effects; shows quality fairly stable across whole-script changes |
| 2026-12-13 | Initialise this repository with proposal, literature and references; no experiments yet | Repository was empty; novelty to be confirmed before implementation |

## Decisions still open

1. **Full new alphabet (C8):** keep Ö, Ğ, Ş, Ç as an optional condition, or drop it to keep focus on oʻ/gʻ?
2. **Datasets:** confirm TUMLU-mini licence and apostrophe form; confirm Belebele uzn_Latn exists; decide whether to use both.
3. **Models:** final list (gated Llama and Gemma need free Hugging Face approval); whether to include an Uzbek-tuned model and an API model.
4. **Prompting:** zero-shot only, or also 5-shot?
5. **Noise-floor control:** which neutral change to use (pilot will decide).
6. **Pilot go/no-go rule:** what effect size in the pilot justifies the full run, and how a null result will be reported.
7. **Licence** for this repository's code and text.
8. **Remaining literature checks** listed at the end of `literature/references.md`.
