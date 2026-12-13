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
| 2026-12-13 | Apostrophe variants C1–C6 are primary; Ö/Ğ (C7) secondary; full reform with Ş/Ç (C8) exploratory only, no hypothesis test | Only C1–C6 change nothing but the mark; Ö/Ğ test unseen orthography; Ş/Ç touch sh/ch in 599/700 items and would confound (proposal §3) |
| 2026-12-13 | Tutuq belgisi and "ng" are never changed | Law OʻRQ-1184 keeps ʼ; ng spelling unchanged; keeps the manipulation to oʻ/gʻ only |
| 2026-12-13 | Primary dataset TUMLU-mini `uzbek` (CC BY 4.0, commit 3523de7); Belebele `uzn_Latn` (CC BY-SA 4.0, commit c8e56b6) secondary | Both verified to contain Uzbek Latin; Belebele's ASCII apostrophes need tutuq disambiguation first |
| 2026-12-13 | Models: Qwen2.5-7B, Llama-3.1-8B-Instruct-Uz, Llama-3.1-8B, Gemma-2-9B (primary); Qwen2.5-1.5B/3B (size series); pinned commits; no API models | Open weights, pinned and reproducible; Uzbek-tuned vs base pair shares a tokenizer |
| 2026-12-13 | Zero-shot, English instruction, next-token letter probabilities; no chain-of-thought | Few-shot examples would also be manipulated; deterministic; cheap (proposal §7) |
| 2026-12-13 | Noise floor = k double spaces at random word boundaries (k = oʻ/gʻ count) | Meaning-neutral, non-orthographic, adds tokens; effects must exceed it |
| 2026-12-13 | Pilot go/no-go rules fixed in advance (proposal §10) | Avoids deciding after seeing results |
| 2026-12-13 | Pilot adds C4 and C5; V1 kept at 40% with the 49% always-B baseline reported beside it (Gulbahor) | N must be chosen on pilot items; changing a pre-registered gate after seeing gold answers is harder to defend |
| 2026-12-13 | Pilot code ready (`experiments/pilot/`); team runs it in Colab on a T4 | Container has no GPU |

## Still open (blockers and checks)

1. **Gated model access:** someone on the team must request access to meta-llama/Llama-3.1-8B-Instruct and google/gemma-2-9b-it on Hugging Face. This does not block the pilot.
2. **Gorgona AI full report [R3]:** the English PDF is located in its public Drive folder, but this 11 MB PDF could not be text-extracted with the tools available in this session. A team member should read it and record which apostrophe characters it tested.
3. **Belebele tutuq word list:** a native speaker must list words where ' after o/g is a tutuq belgisi (for example moʼtabar) before Belebele is used.
4. **Ş/Ç code points:** confirm cedilla forms (U+015E/U+00C7) by copying from the official law text before C8.
5. **Uzbek-tuned model card:** training data and script not yet verified.
6. **Repository licence:** not chosen.
7. **Pilot NF shortfall:** items 516 and 622 cannot get all k double spaces; kept with the achieved count
   (see `experiments/pilot/README.md`).
