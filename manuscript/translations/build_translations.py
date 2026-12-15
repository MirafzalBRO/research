"""Build the Russian and Uzbek translations of the paper (version 2.0).

    python manuscript/translations/build_translations.py      # after manuscript/build.py has the same requirements

Tables come from manuscript/tables/*.md (the same generated files as the English paper): only labels are translated,
decimal points become commas and confidence-interval separators become semicolons. References are copied from the
English manuscript unchanged. Outputs in manuscript/build/: paper_ru.pdf, paper_uz.pdf, competition_ru.pdf,
competition_uz.pdf. The research-fair versions put the English abstract first, as the fair requires.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MS = HERE.parent
sys.path.insert(0, str(MS))
import build  # noqa: E402  (manuscript/build.py: html() and pdf())

LABELS = {
    "ru": [
        ("Δ accuracy vs C1 (pp) [95% CI]", "Δ точности относительно C1 (п.п.) [95% ДИ]"),
        ("Flip rate − NF (pp) [95% CI]", "Доля смен − NF (п.п.) [95% ДИ]"),
        ("Flip rate (%) [95% CI]", "Доля смен ответа (%) [95% ДИ]"),
        ("Harmful / helpful", "Вредные / полезные"),
        ("Accuracy (%)", "Точность (%)"),
        ("Δ accuracy 90% CI (pp)", "90% ДИ Δ точности (п.п.)"),
        ("TOST p, Holm (F2)", "p TOST, Холм (F2)"),
        ("TOST p", "p TOST"),
        ("Equivalence within ±2 pp", "Эквивалентность в пределах ±2 п.п."),
        ("Lower 90% bound (pp)", "Нижняя 90% граница (п.п.)"),
        ("Non-inferiority p, Holm", "p не меньшей эффективности, Холм"),
        ("equivalent (unadjusted)", "эквивалентно (без поправки)"),
        ("not shown", "не показана"),
        ("(unadj.)", "(без поправки)"),
        ("Original (field-level, Python RNG)", "Исходный (по полям, ГСЧ Python)"),
        ("Reanalysis (full input)", "Повторный анализ (полный вход)"),
        ("GEE, exchangeable (full input)", "GEE, взаимозаменяемая (полный вход)"),
        ("Boundary change b (per SD)", "Изменение границ b (на SD)"),
        ("\\|Δn\\| (per SD)", "\\|Δn\\| (на SD)"),
        ("Number of oʻ/gʻ (per SD)", "Число oʻ/gʻ (на SD)"),
        ("Tokenization measure", "Мера токенизации"),
        ("ρ with flip [95% CI]", "ρ со сменой ответа [95% ДИ]"),
        ("ρ with absolute confidence shift [95% CI]", "ρ с абсолютным сдвигом уверенности [95% ДИ]"),
        ("Holm p (F3)", "p Холма (F3)"),
        ("Boundary change b", "Изменение границ b"),
        ("Token-id edit distance d", "Редакционное расстояние по id токенов d"),
        ("Δ accuracy, original analysis", "Δ точности, исходный анализ"),
        ("Δ accuracy, reanalysis", "Δ точности, повторный анализ"),
        ("Holm p, original (exact McNemar)", "p Холма, исходный (точный Мак-Немар)"),
        ("Holm p, reanalysis (cluster-adjusted)", "p Холма, повторный анализ (кластерно скорр.)"),
        ("Exact McNemar p (original)", "p точного теста Мак-Немара (исходный)"),
        ("Cluster-adjusted p", "Кластерно скорр. p"),
        ("Sign-flip p", "p смены знака"),
        ("Holm p, accuracy vs C1 (F1)", "p Холма, точность против C1 (F1)"),
        ("Holm p, accuracy vs NF (F1)", "p Холма, точность против NF (F1)"),
        ("Flips only under c / only under NF", "Смены только при c / только при NF"),
        ("Holm p, flip rate vs NF (F4)", "p Холма, доля смен против NF (F4)"),
        ("Mean Δn", "Среднее Δn"),
        ("Mean \\|Δn\\|", "Среднее \\|Δn\\|"),
        ("Mean b", "Среднее b"),
        ("Mean d", "Среднее d"),
        ("Same count (%)", "То же число (%)"),
        ("Same boundaries (%)", "Те же границы (%)"),
        ("Identical ids (%)", "Те же id (%)"),
        ("| Condition |", "| Условие |"),
        ("| Predictor |", "| Предиктор |"),
        ("(baseline)", "(базовый уровень)"),
        ("C6 mixed", "C6 смесь"),
        ("NF double spaces", "NF двойные пробелы"),
        ("(exploratory)", "(разведочное)"),
    ],
    "uz": [
        ("Δ accuracy vs C1 (pp) [95% CI]", "C1 ga nisbatan Δ aniqlik (f.p.) [95% IO]"),
        ("Flip rate − NF (pp) [95% CI]", "Almashish ulushi − NF (f.p.) [95% IO]"),
        ("Flip rate (%) [95% CI]", "Javob almashish ulushi (%) [95% IO]"),
        ("Harmful / helpful", "Zararli / foydali"),
        ("Accuracy (%)", "Aniqlik (%)"),
        ("Δ accuracy 90% CI (pp)", "Δ aniqlikning 90% IO si (f.p.)"),
        ("TOST p, Holm (F2)", "TOST p, Holm (F2)"),
        ("Equivalence within ±2 pp", "±2 f.p. ichida ekvivalentlik"),
        ("Lower 90% bound (pp)", "Pastki 90% chegara (f.p.)"),
        ("Non-inferiority p, Holm", "Yomon emaslik p si, Holm"),
        ("equivalent (unadjusted)", "ekvivalent (tuzatishsiz)"),
        ("not shown", "koʻrsatilmadi"),
        ("(unadj.)", "(tuzatishsiz)"),
        ("Original (field-level, Python RNG)", "Dastlabki (maydonlar boʻyicha, Python TSG)"),
        ("Reanalysis (full input)", "Qayta tahlil (toʻliq kirish)"),
        ("GEE, exchangeable (full input)", "GEE, almashinuvchan (toʻliq kirish)"),
        ("Boundary change b (per SD)", "Chegaralar oʻzgarishi b (bir SD ga)"),
        ("\\|Δn\\| (per SD)", "\\|Δn\\| (bir SD ga)"),
        ("Number of oʻ/gʻ (per SD)", "Oʻ/gʻ soni (bir SD ga)"),
        ("Tokenization measure", "Tokenizatsiya koʻrsatkichi"),
        ("ρ with flip [95% CI]", "Javob almashishi bilan ρ [95% IO]"),
        ("ρ with absolute confidence shift [95% CI]", "Ishonchning mutlaq siljishi bilan ρ [95% IO]"),
        ("Holm p (F3)", "Holm p (F3)"),
        ("Boundary change b", "Chegaralar oʻzgarishi b"),
        ("Token-id edit distance d", "Token id tahrir masofasi d"),
        ("Δ accuracy, original analysis", "Δ aniqlik, dastlabki tahlil"),
        ("Δ accuracy, reanalysis", "Δ aniqlik, qayta tahlil"),
        ("Holm p, original (exact McNemar)", "Holm p, dastlabki (aniq McNemar)"),
        ("Holm p, reanalysis (cluster-adjusted)", "Holm p, qayta tahlil (klasterga moslashtirilgan)"),
        ("Exact McNemar p (original)", "Aniq McNemar p (dastlabki)"),
        ("Cluster-adjusted p", "Klasterga moslashtirilgan p"),
        ("Sign-flip p", "Ishora almashtirish p"),
        ("Holm p, accuracy vs C1 (F1)", "Holm p, aniqlik C1 ga qarshi (F1)"),
        ("Holm p, accuracy vs NF (F1)", "Holm p, aniqlik NF ga qarshi (F1)"),
        ("Flips only under c / only under NF", "Faqat c da / faqat NF da almashishlar"),
        ("Holm p, flip rate vs NF (F4)", "Holm p, almashish ulushi NF ga qarshi (F4)"),
        ("Mean Δn", "Oʻrtacha Δn"),
        ("Mean \\|Δn\\|", "Oʻrtacha \\|Δn\\|"),
        ("Mean b", "Oʻrtacha b"),
        ("Mean d", "Oʻrtacha d"),
        ("Same count (%)", "Son bir xil (%)"),
        ("Same boundaries (%)", "Chegaralar bir xil (%)"),
        ("Identical ids (%)", "Id lar bir xil (%)"),
        ("| Condition |", "| Shart |"),
        ("| Predictor |", "| Prediktor |"),
        ("(baseline)", "(asosiy daraja)"),
        ("C6 mixed", "C6 aralash"),
        ("NF double spaces", "NF ikki baravar boʻsh joy"),
        ("(exploratory)", "(izlanish)"),
    ],
}

COMPETITION = {
    "ru": ('Рустамжонов Мирафзал (капитан команды), 11 класс, Ангренская специализированная школа, Узбекистан',
           'Категория 5: Информатика / Искусственный интеллект · Версия 2.0, декабрь 2026'),
    "uz": ('Rustamjonov Mirafzal (jamoa sardori), 11-sinf, Angren ixtisoslashtirilgan maktabi, Oʻzbekiston',
           '5-yoʻnalish: Informatika / Sunʼiy intellekt · 2.0-versiya, 2026-yil dekabr'),
}


def localise_numbers(text: str) -> str:
    text = re.sub(r"\[([^\[\]]*?\d), ([−+]?\d[^\[\]]*?)\]", r"[\1; \2]", text)   # CI separator
    return re.sub(r"(?<=\d)\.(?=\d)", ",", text)                                # decimal comma


def table(name: str, lang: str) -> str:
    t = (MS / "tables" / f"{name}.md").read_text(encoding="utf-8")
    for en, tr in LABELS[lang]:
        t = t.replace(en, tr)
    return localise_numbers(t)


def references() -> str:
    en = (MS / "manuscript.md").read_text(encoding="utf-8")
    return en.split("## References\n", 1)[1].split("\n## Author contributions", 1)[0].strip() + "\n"


def resolved(lang: str, competition: bool) -> str:
    md = (HERE / f"manuscript_{lang}.md").read_text(encoding="utf-8")
    md = re.sub(r"<!-- TABLE:(\w+) -->", lambda m: table(m.group(1), lang), md)
    md = md.replace("<!-- REFERENCES -->", references())
    if competition:
        author, date = COMPETITION[lang]
        md = re.sub(r'author:\n  - ".*?"\ndate: ".*?"', f'author:\n  - "{author}"\ndate: "{date}"', md, count=1)
        # the fair requires the English abstract first
        m = re.search(r"(## [^\n]+\n\n.*?)(## Abstract \(English\)\n.*?)(?=## 1\.)", md, flags=re.S)
        md = md[:m.start()] + m.group(2) + m.group(1) + md[m.end():]
    assert "<!-- " not in md
    return md


def main():
    build.BUILD.mkdir(exist_ok=True)
    for lang in ("ru", "uz"):
        for competition in (False, True):
            name = f"{'competition' if competition else 'paper'}_{lang}"
            src = build.BUILD / f"{name}_src.md"
            src.write_text(resolved(lang, competition), encoding="utf-8")
            h = build.html(src, name)
            build.pdf(h, build.BUILD / f"{name}.pdf")
            src.unlink()
            print("built", build.BUILD / f"{name}.pdf")


if __name__ == "__main__":
    main()
