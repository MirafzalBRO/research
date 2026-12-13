"""Pilot metrics and the pre-specified GO/NO-GO decision (protocol v1.0 §10).

    python analyze.py --data test.parquet --runs outputs/ --out outputs/pilot_summary.json

Definitions used (see README.md in this folder for the reasoning):
  flip_rate(c)  = share of the pilot items whose predicted letter under condition c differs
                  from the prediction under C1 (same model, same items).
  delta(c)      = flip_rate(c) - flip_rate(NF), in percentage points.
  MACS(c)       = mean over items of |p_gold(c) - p_gold(C1)|, where p_gold is the probability
                  the model gives the correct letter (softmax over A-D).
  Effect criterion (main framing): for at least one non-exploratory model and at least one
  primary pilot condition c in {C2, C3, C6}: delta(c) >= 3 points OR MACS(c) >= 2 * MACS(NF).
"""
from __future__ import annotations

import argparse
import json
import math
import random
from collections import Counter
from pathlib import Path

import pipeline as P
import uzorth as U

PRIMARY_PILOT = ["C2", "C3", "C6"]
SECONDARY_PILOT = ["C7"]
FULL_RUN_PASSES = 700 * 10   # protocol T4: 700 items x 10 conditions
T4_LIMIT_HOURS = 3.0
T2_PROB_TOL = 1e-3           # "identical outputs": same letter everywhere, probs within this


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from discordant counts b, c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def boot_ci(xs, reps=10000, seed=P.SEED):
    rng = random.Random(seed)
    n = len(xs)
    means = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(reps))
    return means[int(0.025 * reps)], means[int(0.975 * reps) - 1]


def analyze_model(rows, log):
    by = {}
    for r in rows:
        by.setdefault(r["condition"], {})[r["item_id"]] = r
    ids = sorted(by["C1"])
    c1 = by["C1"]
    res = {"model": log["model"], "revision": log["revision"], "n_items": len(ids)}

    # T2 determinism
    rep = by.get("C1_repeat", {})
    same_letter = all(rep[i]["pred"] == c1[i]["pred"] for i in ids) if rep else False
    max_diff = max(abs(rep[i]["probs"][L] - c1[i]["probs"][L]) for i in ids for L in P.LETTERS) if rep else None
    res["T2_same_letters"] = same_letter
    res["T2_max_prob_diff"] = max_diff
    res["T2_pass"] = bool(same_letter and max_diff is not None and max_diff <= T2_PROB_TOL)

    # T4 runtime projection (median seconds per forward pass)
    secs = sorted(r["seconds"] for r in rows)
    med = secs[len(secs) // 2]
    res["T4_median_seconds_per_pass"] = med
    res["T4_projected_hours_full_tumlu"] = med * FULL_RUN_PASSES / 3600
    res["T4_pass"] = res["T4_projected_hours_full_tumlu"] <= T4_LIMIT_HOURS

    # accuracy and validity
    acc = {}
    for cond, d in by.items():
        xs = [1.0 if d[i]["correct"] else 0.0 for i in ids]
        lo, hi = boot_ci(xs)
        acc[cond] = {"acc": sum(xs) / len(xs), "ci95": [lo, hi],
                     "mean_letter_mass": sum(d[i]["letter_mass"] for i in ids) / len(ids),
                     "top_token_is_letter": sum(d[i]["top_token"].strip() in P.LETTERS for i in ids) / len(ids),
                     "pred_distribution": Counter(d[i]["pred"] for i in ids)}
    res["accuracy"] = acc
    gold_counts = Counter(c1[i]["gold"] for i in ids)
    res["majority_baseline"] = max(gold_counts.values()) / len(ids)
    res["V1_acc_C1"] = acc["C1"]["acc"]
    res["V1_pass"] = acc["C1"]["acc"] >= 0.40
    res["exploratory_only"] = acc["C1"]["acc"] < 0.35

    # flips and confidence shifts vs C1
    eff = {}
    for cond in [c for c in by if c not in ("C1", "C1_repeat")]:
        d = by[cond]
        flips = [i for i in ids if d[i]["pred"] != c1[i]["pred"]]
        harmful = sum(1 for i in flips if c1[i]["correct"] and not d[i]["correct"])
        helpful = sum(1 for i in flips if not c1[i]["correct"] and d[i]["correct"])
        b = sum(1 for i in ids if c1[i]["correct"] and not d[i]["correct"])
        c = sum(1 for i in ids if not c1[i]["correct"] and d[i]["correct"])
        eff[cond] = {
            "flip_rate": len(flips) / len(ids), "harmful": harmful, "helpful": helpful,
            "MACS": sum(abs(d[i]["p_gold"] - c1[i]["p_gold"]) for i in ids) / len(ids),
            "mean_signed_shift": sum(d[i]["p_gold"] - c1[i]["p_gold"] for i in ids) / len(ids),
            "acc_diff_vs_C1": acc[cond]["acc"] - acc["C1"]["acc"],
            "mcnemar_p_vs_C1": mcnemar_exact(b, c),
            "mean_extra_tokens_vs_C1": sum(d[i]["n_item_tokens"] - c1[i]["n_item_tokens"] for i in ids) / len(ids),
        }
    nf = eff.get("NF")
    for cond, e in eff.items():
        if nf and cond != "NF":
            e["delta_vs_NF_points"] = 100 * (e["flip_rate"] - nf["flip_rate"])
            e["MACS_ratio_vs_NF"] = (e["MACS"] / nf["MACS"]) if nf["MACS"] > 0 else None
            e["meets_effect_criterion"] = (e["delta_vs_NF_points"] >= 3.0) or (e["MACS"] >= 2 * nf["MACS"])
    res["effects"] = eff
    res["effect_met_primary"] = [c for c in PRIMARY_PILOT if eff.get(c, {}).get("meets_effect_criterion")]
    # N: the single form (C1-C5) with the highest pilot accuracy; ties go to the earlier form (C1 first).
    singles = [c for c in ["C1", "C2", "C3", "C4", "C5"] if c in acc]
    res["N_best_form"] = max(singles, key=lambda c: (acc[c]["acc"], -singles.index(c)))
    res["nf_shortfalls"] = log.get("nf_shortfalls", [])
    return res


def t1_check(data_path, item_ids):
    """T1: round trip byte-identical (and no change outside sites) for every pilot item."""
    items = {it["item_id"]: it for it in P.load_items(data_path)}
    bad = []
    for i in item_ids:
        it = items[i]
        sites = U.find_sites(it["fields"])
        c1, _ = P.build_condition(it, "C1")
        for cond in ["C2", "C3", "C4", "C5", "C6", "C7"]:
            f, _ = P.build_condition(it, cond)
            if [U.round_trip(x) for x in f] != c1 or U.diff_only_at_sites(it["fields"], f, sites, 1 if cond == "C7" else 2):
                bad.append((i, cond))
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    models = []
    for raw in sorted(Path(a.runs).glob("raw_*.jsonl")):
        tag = raw.stem[4:]
        rows = [json.loads(l) for l in raw.open(encoding="utf-8")]
        log = json.loads((Path(a.runs) / f"log_{tag}.json").read_text(encoding="utf-8"))
        models.append(analyze_model(rows, log))
    assert models, "no raw_*.jsonl files found"

    item_ids = json.loads(next(Path(a.runs).glob("log_*.json")).read_text(encoding="utf-8"))["item_ids"]
    t1_bad = t1_check(a.data, item_ids)
    t3_pass = True  # load_items() asserts 4 options and a parseable gold letter for every item

    tech_fail = [f"T1 ({len(t1_bad)} failures)"] if t1_bad else []
    for m in models:
        if not m["T2_pass"]:
            tech_fail.append(f"T2 {m['model']}")
        if not m["T4_pass"]:
            tech_fail.append(f"T4 {m['model']}")

    v1_any = any(m["V1_pass"] for m in models)
    effect_models = [m["model"] for m in models if not m["exploratory_only"] and m["effect_met_primary"]]
    if tech_fail:
        decision = "NO-GO (technical gate failed; one fix attempt allowed): " + ", ".join(tech_fail)
    elif not v1_any:
        decision = "NO-GO (V1: no model reached 40% on C1): redesign per protocol §10"
    elif effect_models:
        decision = "GO, main framing (effect criterion met by: " + ", ".join(effect_models) + ")"
    else:
        decision = "GO, null framing (gates pass; effect criterion not met)"

    summary = {"decision": decision, "T1_failures": t1_bad, "T3_pass": t3_pass, "models": models}
    Path(a.out).write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=dict), encoding="utf-8")
    print(decision)
    for m in models:
        print(f"\n{m['model']}: C1 acc {m['V1_acc_C1']:.2f} (majority baseline {m['majority_baseline']:.2f}); "
              f"T2 {m['T2_pass']}; T4 {m['T4_projected_hours_full_tumlu']:.2f} h")
        for c, e in m["effects"].items():
            print(f"  {c}: flips {e['flip_rate']:.2f} (harmful {e['harmful']}, helpful {e['helpful']}), "
                  f"delta vs NF {e.get('delta_vs_NF_points', float('nan')):.1f} pts, MACS {e['MACS']:.4f}, "
                  f"acc diff {e['acc_diff_vs_C1']:+.2f}, extra tokens {e['mean_extra_tokens_vs_C1']:+.2f}")


if __name__ == "__main__":
    main()
