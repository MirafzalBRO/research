"""Spelling-mark check for the Uzbek translation: oʻ/gʻ must use U+02BB, tutuq must use U+02BC."""
import re, sys
s = open(sys.argv[1], encoding="utf-8").read()
s = re.sub(r"## Abstract \(English\).*?\n## 1\.", "", s, flags=re.S)   # English abstract
s = re.sub(r"^\|.*$", "", s, flags=re.M)                                 # tables (show code points on purpose)
s = re.sub(r"`[^`\n]*`", "", s)
allowed = {"O'Shannessi", "O'Flinning", "Buffalo'dan", "Radio'da"}
words = re.findall(r"[^\s\[\](){}.,;:!?«»\"*]+", s)
bad = sorted({w for w in words if re.search(r"[oOgG][‘'’ʼ`]", w) and w not in allowed and not re.fullmatch(r"[oOgG][‘'’ʼ`]", w)})
bad2 = sorted({w for w in words if re.search(r"(?<![oOgG])ʻ", w) and w not in ("ʻ",)})
tut = sorted({w for w in words if re.search(r"[A-Za-zʻ]ʼ", w)})
wrongtut = sorted({w for w in words if re.search(r"(?<![oOgG])[’']", w) and w not in allowed})
print("o/g with a non-official mark:", bad)
print("ʻ after a letter other than o/g:", bad2)
print("tutuq with wrong character:", wrongtut)
print("tutuq words (U+02BC):", tut)
