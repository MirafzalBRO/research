"""Compare every number in a translation with the English manuscript (both after table insertion)."""
import collections, re, sys

def body(path, english):
    s = open(path, encoding="utf-8").read()
    s = s.split("\n---\n", 1)[1]                                   # drop front matter
    s = re.split(r"\n## (References|Список литературы|Adabiyotlar)\n", s)[0]
    s = re.sub(r"## Abstract \(English\).*?\n## 1\.", "## 1.", s, flags=re.S)
    s = re.sub(r"!\[.*?\]\((.*?)\)", r"\1", s)                      # captions are compared below via text
    return s

def numbers(s, english):
    s = re.sub(r"`[^`\n]*`", " ", s)                               # code, hashes, paths
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"fig\d_\w+\.png", " ", s)
    s = re.sub(r"\b(Qwen2\.5-7B(-Instruct)?|Qwen2\.5|Llama-3\.1-8B-Instruct-Uz|FLORES-200|TUMLU-mini|U\+[0-9A-F]+(/[0-9A-F]+)?|NF4|float16|SHA-256|CC BY(-SA)? 4\.0|Apache-2\.0|C[1-8]|F[1-4]|H[1-3]|T[1-4]|V1|S[1-6])\b", " ", s)
    if english:
        s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)                   # 9,263 -> 9263
    else:
        s = re.sub(r"(?<=\d)[   ](?=\d{3}\b)", "", s)     # 9 263 -> 9263
        s = re.sub(r"(?<=\d),(?=\d)", ".", s)                       # 57,7 -> 57.7
    return collections.Counter(re.findall(r"\d+(?:\.\d+)?", s))

en = numbers(body(sys.argv[1], True), True)
for path in sys.argv[2:]:
    tr = numbers(body(path, False), False)
    missing, extra = en - tr, tr - en
    print(path, "| numbers in English:", sum(en.values()), "| missing:", dict(missing), "| extra:", dict(extra))
