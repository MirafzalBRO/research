# Research proposal

Last updated: 2026-12-13. Status: draft, experiment not started.

## 1. Research question

When only the character used in Uzbek oʻ and gʻ changes, or the letters are replaced by the officially
adopted Ö and Ğ, does a large language model change which answer it chooses on the same multiple-choice
question? Does the size of the change follow the number of extra tokens each spelling produces?

## 2. Hypotheses

- **H1.** Within each model, spellings that its tokenizer splits into more tokens give lower accuracy and
  more answer flips than its best-tokenized spelling.
- **H2.** Normalising mixed, real-world spelling to one form recovers most of that loss.
- **H3.** Ö/Ğ lowers accuracy more than any apostrophe variant in models trained before the alphabet reform,
  because these forms are rare in training data.

Expected size (a guess, not evidence): small, at most a few accuracy points. Larger in small models, near
zero for tokenizers that already normalise apostrophes. Prior work that points to small effects:
Gorgona AI (apostrophe choice changes token counts by 0.6–4.2%) and Kletz et al. 2026 (answer quality fairly
stable across whole-script changes). See `literature/review.md`.

## 3. Why it is original (and its limits)

- Prior Uzbek work measured **token cost** of apostrophe variants and scripts (Gorgona AI 2026; Kurbanov
  2026, unpublished) but did not test answers. Gorgona states answer quality was not tested.
- Prior work linking tokenization to accuracy compares **different languages** (Galyukshev and Alimova 2026;
  TokLens 2026; Token Tax 2025), so tokenization is confounded with training data. Changing one character
  inside the same question removes that confound.
- UzBLiMP (2026 preprint) tested the reformed alphabet on grammar judgements only, not on exam reasoning.
- Limit: robustness to typing variation is a standard idea in NLP. The claim is narrow: a controlled,
  within-Uzbek test linking token overhead to answer changes, including the Ö/Ğ reform.

## 4. Conditions

Every condition uses the same items, options, option order and prompt. Only the character after o/g changes,
in both question and options. The tutuq belgisi (for example maʼno, taʼlim) is left unchanged in all conditions.

| Code | Form of oʻ / gʻ | Unicode | Purpose |
| --- | --- | --- | --- |
| C0 | As in the source dataset | varies | Original text |
| C1 | oʻ gʻ | U+02BB | Official form; baseline |
| C2 | o‘ g‘ | U+2018 | Common in news and word processors |
| C3 | o' g' | U+0027 | Most common when typing |
| C4 | o\` g\` | U+0060 | Informal substitute |
| C5 | oʼ gʼ | U+02BC | Used by some software and keyboards |
| C6 | Mixed | C1–C5 per occurrence, fixed seed | Imitates real-world text |
| C7 | Ö ö, Ğ ğ | U+00D6/U+00F6, U+011E/U+011F | Officially adopted forms (extra condition) |
| C8 (optional, open decision) | Ö, Ğ, Ş, Ç | also changes sh/ch | Full new alphabet; reported separately |
| N | C6 normalised to each model's best form | – | Tests H2 |

## 5. Datasets

| Dataset | Size | Task | Status |
| --- | --- | --- | --- |
| TUMLU-mini, Uzbek Latin | 700 (7 subjects × 100, incl. maths) | Exam multiple choice | Peer-reviewed (ACL 2025). To check: licence, apostrophe used, share of items with oʻ/gʻ |
| Belebele, uzn_Latn | 900 (not yet confirmed) | Reading comprehension | To check: split exists, licence |
| UzLiB | not stated | Linguistics quiz | Not recommended: spelling questions are changed by the manipulation |

## 6. Candidate models

| Model | Sizes | Reason | Access |
| --- | --- | --- | --- |
| Qwen2.5-Instruct | 1.5B, 3B, 7B | One tokenizer, three sizes | Open |
| Llama-3.2-Instruct | 1B, 3B | Different tokenizer family | Gated (free approval) |
| Gemma-2-it | 2B, 9B | Google tokenizer family | Gated (free approval) |
| Uzbek-tuned open model | ~8B | Does Uzbek training remove the effect? | Not yet identified (unverified) |
| Gemini, free API tier (optional) | – | Possible negative control (Gemini tokenizer reportedly normalises apostrophes) | Free-tier limits |

Hardware: free Google Colab T4; 7–9B models in 4-bit.

## 7. Measures

Score each option by model log-likelihood (deterministic; no text generation).

- **Flip rate:** share of items whose chosen option differs from C1; harmful (correct→wrong) and helpful
  (wrong→correct) reported separately.
- **Confidence shift:** change in the correct option's probability, or its margin over the best wrong option.
- **Accuracy:** per condition, model and subject, with 95% bootstrap intervals. Paired difference from C1
  by McNemar's test, Holm correction.
- **Tokenization:** tokens per item, extra tokens vs C1, tokens per affected word. Optional: vocabulary
  coverage measure from Kletz et al. 2026.
- **Key test:** within each model, logistic regression of flip on extra tokens and number of oʻ/gʻ in the item.
  Poster version: Spearman correlation of extra tokens with confidence shift.

## 8. Controls

1. Round-trip check: map every variant back to C1; text must be byte-identical.
2. Only replace an apostrophe-like mark directly after o, O, g, G; hand-check edge cases (quotation marks).
3. Items without oʻ/gʻ are identical across conditions and must show zero flips.
4. Instructions in English, identical across conditions; few-shot examples converted like the test item.
5. Same option letters, order and scoring code; run C1 twice to confirm identical results.
6. Noise floor: one meaning-neutral change (for example a double space) to show how much any small change moves answers. Pilot first.
7. Pin model revisions and library versions.
8. A native speaker checks 30 converted C7 items.

## 9. Plan

1. Settle open decisions (`decisions.md`).
2. Pilot: 100 TUMLU-mini items, 2 models, conditions C1, C3, C7 and the noise floor. Estimate effect size.
3. Full run, analysis, write-up and 250-word English abstract by 3 January 2027.
