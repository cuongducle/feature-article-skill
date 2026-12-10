#!/usr/bin/env python3
"""Lint a feature article (format: references/format.md). Local, deterministic, free.

usage: lint_article.py ARTICLE.md [--plan] [--facts research/facts.md] [--quotes research/quotes.md]
                                  [--details research/details.md] [--style] [--json OUT] [--clean OUT.md]
                                  [--max-sentence N] [--strict]

--plan     check only the plan (frontmatter, section metadata, declared turns, reveals) before any prose exists
--facts    check that every [Fxxx] cited exists in the ledger and that each figure is in the rows its paragraph cites
--quotes   check that every quotation of four words or more is verbatim in the quotes file and cited by its id
--details  check that every [Dnn] cited exists in the details file
--style    apply the reference magazine's English house sheet (opt-in: only this flag or `style: new-yorker` in the frontmatter; never the default)
--clean    also write the copy without tags or metadata, sections separated by a line with one asterisk

Rules the parser applies: a tag anywhere on a paragraph covers every sentence on that paragraph; sentences are not
split inside quotations; turns are counted from the declaration `turn: yes`, never from a word lexicon, so nobody
edits words to please a lexicon.
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

ABBREV = {"mr", "mrs", "ms", "dr", "prof", "st", "vs", "no", "fig", "approx", "jr", "sr", "u.s", "u.k", "i.e", "e.g", "a.m", "p.m"}
CJK = ("ja", "zh")
TAG = re.compile(r"\[(?:F\d+|Q\d+|D\d+|N\d+)\]")
SPAN = re.compile(r"“([^”]+)”|\"([^\"]+)\"|„([^“]+)“|«([^»]+)»|「([^」]+)」|『([^』]+)』")
QOPEN = {"“": "”", "\"": "\"", "‘": "’", "«": "»", "„": "“"}
SUPER = re.compile(r"\b(first|largest|biggest|smallest|oldest|earliest|fastest|youngest|unique|unprecedented|record|the most)\b", re.I)
SOFT_SUPER = re.compile(r"\b(only|never)\b", re.I)
FAD = re.compile(r"\b(icon|icons|iconic|awesome|arguably|tapestry|delv(?:e|es|ed|ing)|game-changer|game-changing|unleash(?:es|ed|ing)?|bustling|nestled|testament)\b|in today's society|more than just", re.I)
INTENS = re.compile(r"\b(very|really|incredibly|extremely|absolutely|totally|literally)\b", re.I)
SMALL = set("a an the of in on and or to at for from with by".split())
PARTS = ("lead", "nut", "scene", "background", "reflection", "turn", "ending")
SEQUENCES = ("chronological", "frame", "thematic", "converging", "escalation", "argument", "dialogue")
ENDINGS = ("last word", "callback", "look back", "open")
META_KEYS = ("part", "function", "reveal", "withhold", "turn", "scene", "reflection", "quotes", "facts", "details")
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
STYLE = [
    (r"\bpercent\b", "percent: the house writes per cent"),
    (r"\bemails?\b", "email: the house writes e-mail"),
    (r"\bOK\b", "OK: the house writes O.K."),
    (r"\btowards\b", "towards: the house writes toward"),
    (r"\bamongst\b", "amongst: the house writes among"),
    (r"\bthe (?:1[89]|20)\d0s\b", "the 1950s: the house writes the nineteen-fifties"),
    (r"\bWorld War (?:I|II|1|2)\b", "World War II: the house writes the Second World War"),
    (r"\b(?:" + MONTHS + r") \d{1,2},", "May 30,: the house writes May 30th"),
    (r"\bdifferent than\b", "different than: write different from"),
    (r"\b(?:teenagers?|teenage)\b", "teenager: the house writes teen-ager"),
    (r"\b(?:focused|focusing|focuses)\b", "focused: the house writes focussed"),
    (r"\belite\b", "elite: the house writes élite"),
    (r"\bcooperat", "cooperate: the house writes coöperate"),
    (r"\s[,.;:!?](?!\d)", "space before punctuation"),
]
LANG = {
    "en": dict(max_words=60, median=(12, 30), p90=50, min_quote=4, marks=".!?", i=r"\bI\b",
               honesty=["we don't know", "no one knows", "nobody knows", "not known", "unknown", "disputed", "disagree", "still argue", "probably", "likely", "may have", "might have", "by his own account", "by her own account", "by one account", "the story goes", "legend", "cannot confirm", "unclear", "it is not clear", "it's not clear", "appears to", "according to"],
               attribution=["said", "says", "told", "wrote", "writes", "according to", "recalled", "noted", "asked", "replied", "explained", "described"],
               own=["told me", "when i met", "i visited", "i called", "i interviewed", "i asked", "i spent", "i watched", "i saw", "i heard", "i noticed", "i stood", "i sat", "i walked", "i drove", "i arrived", "we met", "my visit"],
               but=["but"],
               stop="a an the and or but if of to in on at for with from by as is are was were be been it its this that these those he she they his her their there here what which who when where why how not no yes you we i our your my me him them us so then than because while into over after before about up out one two also just even only more most some any all".split()),
    "de": dict(max_words=55, median=(12, 28), p90=48, min_quote=4, marks=".!?", i=r"\b[Ii]ch\b",
               honesty=["man weiß nicht", "niemand weiß", "unbekannt", "umstritten", "wahrscheinlich", "vermutlich", "der sage nach", "angeblich", "nicht belegt", "nach angaben", "nach Informationen"],
               attribution=["sagte", "sagt", "schrieb", "schreibt", "laut", "berichtet", "erzählte", "erinnerte sich", "fragte", "antwortete", "erklärte"],
               own=["erzählte mir", "als ich", "ich besuchte", "ich rief", "ich fragte", "ich sah", "ich hörte", "ich stand", "ich saß", "ich traf"],
               but=["aber", "jedoch"], stop=[]),
    "vi": dict(max_words=65, median=(12, 32), p90=52, min_quote=4, marks=".!?", i=r"\b[Tt]ôi\b",
               honesty=["không ai biết", "chưa rõ", "không rõ", "còn tranh cãi", "theo truyền thuyết", "tương truyền", "có lẽ", "có thể", "theo lời", "chưa xác định", "theo nhiều nguồn"],
               attribution=["nói", "cho biết", "kể", "viết", "theo lời", "nhớ lại", "đáp", "giải thích", "trả lời"],
               own=["kể với tôi", "kể với", "tôi gặp", "tôi đến", "tôi gọi điện", "tôi hỏi", "tôi chứng kiến"],
               but=["nhưng", "tuy nhiên"], stop=[]),
    "ja": dict(max_words=110, median=(15, 60), p90=80, min_quote=6, marks="。！？", i="私",
               honesty=["わかっていない", "不明", "諸説", "といわれる", "とされる", "伝わる", "はっきりしない"],
               attribution=["によると", "語った", "話した", "説明した", "述べた", "書いた"],
               own=["私に語った", "私に話した", "私が会った", "私が訪ねた"], but=["しかし", "だが"], stop=[]),
    "zh": dict(max_words=100, median=(15, 55), p90=75, min_quote=6, marks="。！？", i="我",
               honesty=["不得而知", "未知", "有争议", "据说", "相传", "可能", "尚不清楚"],
               attribution=["据", "记载", "报道", "表示", "写道", "告诉记者"],
               own=["告诉记者", "接受采访时", "我见到", "我采访"], but=["但是", "然而"], stop=[]),
}
SCALE = {"thousand": 1e3, "million": 1e6, "billion": 1e9, "percent": 1.0, "%": 1.0, "per cent": 1.0}
NUM_RE = re.compile(r"(\$|€|£)?\s?(\d[\d,]*(?:\.\d+)?)\s?(thousand|million|billion|percent|%|per cent)?", re.I)
FIG = re.compile(r"\$?\d[\d,\.]*")


def is_cjk(lang):
    return lang in CJK


def bare(s):
    return TAG.sub("", s).strip()


def count_tokens(text, lang):
    text = bare(text)
    if is_cjk(lang):
        return len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff]", text))
    return len([t for t in re.split(r"\s+", text) if t])


def split_sentences(text, lang):
    marks = LANG.get(lang, LANG["en"])["marks"]
    if is_cjk(lang):
        parts = re.split(r"(?<=[。！？!?])", text)
        return [re.sub(r"\s+", " ", p).strip() for p in parts if p.strip() and re.search(r"\w", p)]
    out, buf, quote = [], [], None
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if quote:
            if ch == quote:
                quote = None
            buf.append(ch); i += 1; continue
        if ch in QOPEN:
            close = QOPEN[ch]
            j = text.find(close, i + 1)
            if j != -1 and j - i <= 600:
                quote = close
            buf.append(ch); i += 1; continue
        if ch in marks:
            j = i + 1
            while j < n and text[j] in marks:
                j += 1
            word = re.search(r"([A-Za-z]*)$", "".join(buf))
            w = (word.group(1) if word else "").lower()
            prev_digit = i > 0 and text[i - 1].isdigit()
            next_digit = j < n and text[j].isdigit()
            if w in ABBREV or (len(w) == 1 and w.isalpha()) or (prev_digit and next_digit):
                buf.append(text[i:j]); i = j; continue
            k = j
            mt = re.match(r"\s*(?:\[[^\]]*\]\s*)*", text[j:])
            if mt:
                k = j + mt.end()
            out.append(re.sub(r"\s+", " ", "".join(buf) + text[i:k]).strip())
            buf = []
            i = k
            continue
        buf.append(ch); i += 1
    tail = re.sub(r"\s+", " ", "".join(buf)).strip()
    if tail:
        out.append(tail)
    return [s for s in out if s and re.search(r"\w", s)]


def content_words(text, lang):
    if is_cjk(lang):
        return set(re.findall(r"[\u3040-\u30ff\u3400-\u9fff]{2,}", text))
    stop = set(LANG.get(lang, LANG["en"]).get("stop") or [])
    return {w[:5] for w in re.findall(r"[^\W\d_]{4,}", text.lower()) if w not in stop}


def looks_factual(bs, lang, names=()):
    if re.search(r"\d|[$€£¥]", bs):
        return True
    if is_cjk(lang):
        return False
    proper = [w for w in re.findall(r"\b[A-ZÀ-Ỹ][a-zà-ỹ]+", bs[1:]) if w.lower() not in names]
    return len(set(proper)) >= 2


# ---------- the files ----------

def smart(text, lang):
    """Straight quotation marks to typographic ones, for the clean copy only."""
    out, open_dq = [], True
    for i, ch in enumerate(text):
        if ch == '"':
            out.append(("„" if open_dq else "“") if lang == "de" else ("“" if open_dq else "”"))
            open_dq = not open_dq
        elif ch == "'":
            prev = text[i - 1] if i else " "
            nxt = text[i + 1] if i + 1 < len(text) else " "
            out.append("’" if prev.isalnum() else ("‘" if nxt.isalnum() else "’"))
        else:
            out.append(ch)
    return "".join(out)


def parse_table(path):
    rows, header = [], None
    if not path or not Path(path).exists():
        return rows
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
            continue
        if header is None:
            header = [c.lower() for c in cells]
            continue
        rows.append({h: (cells[i] if i < len(cells) else "") for i, h in enumerate(header)})
    return rows


def norm(s, lang):
    s = re.sub(r"[„“”«»「」『』]", '"', s)
    s = re.sub(r"[’‘`]", "'", s)
    if not is_cjk(lang):
        s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def is_title(span):
    words = re.findall(r"[A-Za-z][\w'’-]*", span)
    big = [w for w in words if w.lower() not in SMALL]
    return len(words) >= 2 and bool(big) and all(w[0].isupper() for w in big)


def spans(text):
    return [next(g for g in m.groups() if g is not None) for m in SPAN.finditer(text)]


def strip_spans(text):
    return SPAN.sub(" ", text)


def long_span(sp, lang):
    return len(sp.split()) >= LANG.get(lang, LANG["en"])["min_quote"] if not is_cjk(lang) else len(sp) >= LANG[lang]["min_quote"]


NUM_RE_DE = re.compile(r"(\$|€|£)?\s?(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?\s?(Tausend|Millionen|Milliarden|Prozent|nghìn|ngàn|triệu|tỷ|phần trăm|%|per cent)?", re.I)
SCALE_DE = {"tausend": 1e3, "millionen": 1e6, "milliarden": 1e9, "prozent": 1.0, "nghìn": 1e3, "ngàn": 1e3, "triệu": 1e6, "tỷ": 1e9, "phần trăm": 1.0, "%": 1.0, "per cent": 1.0}
DOT_THOUSANDS = ("de", "vi")  # 1.000 and 1,5 against 1,000 and 1.5


def numbers_in(text, with_dates=False, lang="en"):
    """Figures with their value, read in the language's own convention: dot thousands and comma decimals in German and Vietnamese."""
    out = []
    if lang in DOT_THOUSANDS:
        for m in NUM_RE_DE.finditer(text):
            dec = m.group(3)
            try:
                v = float(m.group(2).replace(".", "") + ("." + dec if dec else ""))
            except ValueError:
                continue
            out.append((m.group(0).strip().strip(","), v * SCALE_DE.get((m.group(4) or "").lower(), 1.0)))
    else:
        for m in NUM_RE.finditer(text):
            raw = m.group(2)
            try:
                v = float(raw.replace(",", ""))
            except ValueError:
                continue
            out.append((m.group(0).strip().strip(","), v * SCALE.get((m.group(3) or "").lower(), 1.0)))
    if with_dates:
        for d in re.finditer(r"\b(1[5-9]\d\d|20\d\d)(?:-(\d{2}))?(?:-(\d{2}))?", text):
            out.append((d.group(0), float(d.group(1))))
            if d.group(2):
                out.append((d.group(0), float(d.group(2))))
            if d.group(3):
                out.append((d.group(0), float(d.group(3))))
    return out


def word_range(spec, default):
    m = re.match(r"^\s*(\d+)\s*(?:-|–|to| )\s*(\d+)\s*$", spec or "")
    return (int(m.group(1)), int(m.group(2))) if m else default


def covered(v, pool):
    return any(abs(v - p) <= (0.10 if v and abs(v - p) <= 0.10 * p else 0.05) * max(abs(p), 1.0) for p in pool)


def parse(path):
    text = Path(path).read_text(encoding="utf-8")
    meta, body = {}, text
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2)
    sections, cur, prose = [], None, False
    for raw in body.splitlines():
        line = raw.strip()
        h = re.match(r"^## (P\d+)\s*\|\s*([^|]*?)(?:\|\s*(\d+))?\s*$", line)
        if h:
            cur = dict(id=h.group(1), title=h.group(2).strip(), target=int(h.group(3)) if h.group(3) else None, meta={}, paras=[])
            sections.append(cur); prose = False; continue
        if cur is None or not line:
            continue
        mk = re.match(r"^([a-z_]{2,24}):\s*(.*)$", line)
        if mk and not prose and mk.group(1) in META_KEYS:
            cur["meta"][mk.group(1)] = mk.group(2).strip(); continue
        cur["paras"].append(line); prose = True
    return meta, sections


def ids_of(s):
    return set(re.findall(r"[FQDN]\d+", " ".join(s["meta"].get(k, "") for k in ("facts", "quotes", "details")) + " " + " ".join(s["paras"])))


def yes(s, key):
    return s["meta"].get(key, "").strip().lower().startswith("y")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("article")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--facts")
    ap.add_argument("--quotes")
    ap.add_argument("--details")
    ap.add_argument("--style", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--clean")
    ap.add_argument("--packet", nargs="?", const="check", help="write check/claims.md and check/quotes.md from the tags (default folder: check)")
    ap.add_argument("--max-sentence", type=int)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    meta, sections = parse(a.article)
    lang = (meta.get("language") or "en").lower()
    prof = dict(LANG.get(lang, LANG["en"]))
    max_words = a.max_sentence or prof["max_words"]
    target = float(meta.get("target_words") or 0)
    names = {n.strip().lower() for n in meta.get("names", "").split(",") if n.strip()}
    reporting, narrator = (meta.get("reporting") or "").lower(), (meta.get("narrator") or "").lower()
    style_on = a.style or (meta.get("style") or "").lower() == "new-yorker"

    ledger = {r["id"]: r for r in parse_table(a.facts) if re.fullmatch(r"F\d+", r.get("id", ""))} if a.facts else {}
    qrows = {r["id"]: r for r in parse_table(a.quotes) if re.fullmatch(r"Q\d+", r.get("id", ""))} if a.quotes else {}
    qnorm = {qid: norm(re.sub(r"\s+", " ", r.get("words", "")), lang) for qid, r in qrows.items()}
    drows = {r["id"]: r for r in parse_table(a.details) if re.fullmatch(r"D\d+", r.get("id", ""))} if a.details else {}
    pool_all = [v for r in ledger.values() for _, v in numbers_in(r.get("claim", "") + " " + r.get("note", "") + " " + r.get("date", ""), with_dates=True, lang=lang)]

    lines, issues = [], []

    def say(level, msg):
        lines.append(f"{level:4} {msg}")
        if level in ("WARN", "FAIL"):
            issues.append(dict(level=level, message=msg))

    if not sections:
        say("FAIL", "no sections found; expected '## P01 | title | 380' headers")
        print("\n".join(lines)); sys.exit(1)
    metrics = dict(article=a.article, language=lang, sections=[], totals={}, plan={})
    say("INFO", f"{len(sections)} sections | language {lang} | reporting {reporting or 'unset'} | narrator {narrator or 'unset'} | target {target or 'n/a'} words")
    if not a.quotes and not a.plan:
        say("INFO", "no quotes file given (--quotes research/quotes.md); quotations are not being checked")

    # ---------- plan checks (always) ----------
    plan = metrics["plan"]
    for k in ("genre", "drive", "headline", "dek", "names", "lead", "question", "controlling_idea", "sequence", "ending", "turns", "reveals", "reporting", "narrator", "protagonist", "want", "obstacle", "stakes", "competing_answers"):
        if not meta.get(k):
            say("WARN", f"frontmatter misses `{k}`" + (" (needed before drafting)" if a.plan else ""))
    ids = [s["id"] for s in sections]
    if ids != [f"P{i + 1:02d}" for i in range(len(sections))]:
        say("WARN", f"section ids should run P01.. in order, got {ids}")
    if meta.get("sequence") and meta["sequence"] not in SEQUENCES:
        say("WARN", f"sequence must be one of {', '.join(SEQUENCES)}")
    if meta.get("ending") and meta["ending"] not in ENDINGS:
        say("WARN", f"ending must be one of {', '.join(ENDINGS)}")
    if meta.get("reporting") and reporting not in ("notes", "documents", "web"):
        say("WARN", "reporting must be notes, documents or web")
    if meta.get("narrator") and narrator not in ("absent", "witness", "participant"):
        say("WARN", "narrator must be absent, witness or participant")
    if narrator == "absent" and reporting == "notes":
        say("INFO", "narrator: absent with the writer's own notes: describe what the notes record without 'I', and cite each [Dnn] or [Qn]")
    reveals = [x for x in re.split(r"\s*\|\|\s*", meta.get("reveals", "")) if "=" in x]
    plan["reveals"] = len(reveals)
    if meta.get("reveals") and len(reveals) < 3:
        say("WARN", f"only {len(reveals)} reveals; aim for the thing itself, why it matters, the cost, the turn, the state of it now")
    for item in reveals:
        q, gold = item.split("=", 1)
        if ";" in gold:
            say("WARN", f"compound reveal '{q.strip()[:50]}': one fact per reveal, split it")
        mm = re.search(r"\((P\d+)\)\s*$", gold)
        if not mm:
            say("WARN", f"reveal '{q.strip()[:40]}' has no planned section (Pnn)")
        elif mm.group(1) not in ids:
            say("WARN", f"reveal '{q.strip()[:40]}' planned at unknown section {mm.group(1)}")
    headline, dek = meta.get("headline", ""), meta.get("dek", "")

    hw, dw = word_range(meta.get("headline_words"), (3, 12)), word_range(meta.get("dek_words"), (10, 30))
    if headline:
        nw = len(headline.split())
        if not hw[0] <= nw <= hw[1]:
            say("WARN" if meta.get("headline_words") else "INFO", f"headline is {nw} words; {'the brief sets' if meta.get('headline_words') else 'the reference magazine measures'} {hw[0]} to {hw[1]}" + ("" if meta.get("headline_words") else " (median 6). Set `headline_words:` in the frontmatter to enforce your publication's"))
        if names and not any(n in headline.lower() for n in names):
            say("INFO", "headline names no one from `names:`; fine when the angle carries it, weak when it does not")
        if len(re.findall(r"\d[\d,\.]*", headline)) > 2:
            say("WARN", "headline carries more than 2 numbers")
    if dek and not dw[0] <= len(dek.split()) <= dw[1]:
        say("WARN" if meta.get("dek_words") else "INFO", f"dek is {len(dek.split())} words; {'the brief sets' if meta.get('dek_words') else 'the reference magazine measures'} {dw[0]} to {dw[1]}" + ("" if meta.get("dek_words") else " (median 20). Set `dek_words:` to enforce your publication's"))
    declared = re.findall(r"P\d+", meta.get("turns", ""))
    turn_secs = [s["id"] for s in sections if yes(s, "turn")]
    plan["turn_sections"] = turn_secs
    need_turns = 2 if (target == 0 or target >= 3000) else 1
    if len(sections) >= 3 and len(turn_secs) < need_turns:
        say("WARN", f"{len(turn_secs)} section(s) declare `turn: yes`; a piece of this length needs {need_turns} (reversals predicted popularity, Knight et al. 2024)")
    elif turn_secs:
        say("PASS", f"declared turns at {', '.join(turn_secs)}" + (f" (frontmatter says {declared})" if declared and declared != turn_secs else ""))
    for d in declared:
        if d not in ids:
            say("WARN", f"`turns:` names unknown section {d}")
    parts = [s["meta"].get("part", "").strip() for s in sections]
    for s, p in zip(sections, parts):
        if p not in PARTS:
            say("WARN", f"{s['id']} `part:` must be one of {', '.join(PARTS)}")
    if parts and "nut" not in parts:
        say("WARN", "no section declares `part: nut`: the paragraph that says what the piece is about and why now")
    if parts and parts[0] != "lead":
        say("WARN", "the first section should declare `part: lead`")
    if parts and parts[-1] != "ending":
        say("WARN", "the last section should declare `part: ending`")
    run = 0
    for s in sections:
        run = 0 if yes(s, "reflection") else run + 1
        if run == 3:
            say("WARN", f"three sections in a row without a reflection (up to {s['id']}); a piece needs anecdote and reflection alternating")
    run = 0
    for s in sections:
        pure = yes(s, "reflection") and not yes(s, "scene")
        run = run + 1 if pure else 0
        if run == 2:
            say("WARN", f"two sections of pure reflection in a row (at {s['id']}); return to the action")
    if meta.get("lead") and meta["lead"] not in ids_of(sections[0]):
        say("WARN", f"the first section does not cite `{meta['lead']}`, the lead chosen in pitch.md")

    # ---------- sections ----------
    per, all_sents, all_words, cum = [], [], 0, []
    for s in sections:
        text = " ".join(s["paras"])
        words = count_tokens(text, lang)
        cum.append((s["id"], words, yes(s, "turn"), s["meta"].get("part", "").strip()))
        all_words += words
        missing = [k for k in ("part", "function", "reveal", "withhold", "turn", "scene", "reflection") if k not in s["meta"]]
        if missing:
            say("WARN", f"{s['id']} metadata missing: {', '.join(missing)}")
        alltext = " ".join(s["meta"].get(k, "") for k in ("facts", "quotes", "details")) + " " + text
        for fid in re.findall(r"F\d+", alltext):
            if ledger and fid not in ledger:
                say("WARN", f"{s['id']} cites fact id not in the ledger: {fid}")
        for qid in re.findall(r"Q\d+", alltext):
            if qrows and qid not in qrows:
                say("WARN", f"{s['id']} cites quote id not in the quotes file: {qid}")
        for did in re.findall(r"D\d+", alltext):
            if drows and did not in drows:
                say("WARN", f"{s['id']} cites detail id not in the details file: {did}")
        bm = dict(id=s["id"], title=s["title"], words=words, paragraphs=len(s["paras"]), sentences=0, quotes=0, numbers=0, median=0, part=s["meta"].get("part", "").strip())
        if a.plan:
            per.append(bm); continue
        if not s["paras"]:
            say("WARN", f"{s['id']} has no prose")
        sents, n_quotes, fp_hits, untag, own_hits, own_untagged = [], 0, [], [], [], []
        for p in s["paras"]:
            bp = bare(p)
            fids = re.findall(r"F\d+", p)
            cited = set(re.findall(r"[FQDN]\d+", p))
            pw = count_tokens(bp, lang)
            if pw > 220:
                say("WARN", f"{s['id']} paragraph of {pw} words; the measured average is 74 to 168, split it")
            pool = [v for fid in fids if fid in ledger for _, v in numbers_in(ledger[fid].get("claim", "") + " " + ledger[fid].get("note", "") + " " + ledger[fid].get("date", ""), with_dates=True, lang=lang)] or pool_all
            else_where = []
            for raw, v in numbers_in(bp, lang=lang):
                if v < 1000 and float(v).is_integer() and 1500 <= v <= 2100:
                    ok = any(abs(v - x) < 0.5 for x in pool)
                else:
                    ok = covered(v, pool)
                if not ok and not covered(v, pool_all):
                    say("WARN", f"{s['id']} figure not in the rows it cites: {raw!r} (tag the row that holds it, or fix the number)")
                elif not ok:
                    holders = [fid for fid, r in ledger.items() if covered(v, [x for _, x in numbers_in(r.get("claim", "") + " " + r.get("note", "") + " " + r.get("date", ""), with_dates=True, lang=lang)])]
                    else_where.append((raw, holders[:4]))
            if else_where:
                add = sorted({fid for _, fids in else_where for fid in fids})
                say("INFO", f"{s['id']} figures in the ledger but in rows this paragraph does not cite ({', '.join(r for r, _ in else_where)}): add {', '.join(add) or 'the rows that hold them'} in one edit, or leave them")
            n_fig = len(FIG.findall(bp))
            if n_fig > 8:
                say("WARN", f"{s['id']} paragraph carries {n_fig} figures; at most 8, round the rest or move them to check/claims.md")
            a_grade = {fid for fid in fids if (ledger[fid].get("confidence", "") or "").strip().upper().startswith("A")} if fids else set()
            p_own = False
            for sp in spans(p):
                if not long_span(sp, lang):
                    continue
                n_quotes += 1
                if lang == "en" and is_title(sp):
                    continue
                pieces = [x for x in (norm(re.sub(r"\[[^\]]*\]", "", x), lang).strip(" .,;:!?\"'") for x in re.split(r"\.\.\.|…", sp)) if x]
                hit = set()
                for piece in pieces:
                    hit |= {qid for qid, w in qnorm.items() if piece in w}
                if qnorm and len(hit) < len(pieces):
                    msg = f"{s['id']} quotation not in the quotes file: “{sp[:70]}” (copy the exact words, or make it a paraphrase without quotation marks)"
                    if lang == "en":
                        say("WARN", msg)
                    else:
                        say("INFO", msg + "; a title in quotation marks is exempt, ignore this line")
                elif hit and not (hit & cited) and not (hit & set(re.findall(r"Q\d+", s["meta"].get("quotes", "")))):
                    say("INFO", f"{s['id']} quotation matches {', '.join(sorted(hit))}; cite it on this paragraph")
            for sent in split_sentences(bp, lang):
                l = count_tokens(sent, lang)
                tagged = bool(TAG.search(p))
                sents.append(sent)
                if l > max_words:
                    say("WARN", f"{s['id']} long sentence ({l} > {max_words}): {sent[:80]}")
                outside = strip_spans(sent)
                if SUPER.search(outside) and not a_grade:
                    say("WARN", f"{s['id']} superlative without an A-grade row on this paragraph: {outside.strip()[:70]}")
                low = outside.lower()
                for ph in prof.get("own", []):
                    if ph in low:
                        own_hits.append(ph); p_own = True
                        break
                if narrator == "absent" and re.search(prof["i"], outside):
                    fp_hits.append(outside.strip()[:70])
                if not tagged and looks_factual(sent, lang, names):
                    untag.append(sent[:80])
            if p_own and not re.search(r"[QD]\d+", p):
                own_untagged.append(bp[:60])
        if own_hits:
            if reporting in ("web", "documents"):
                say("WARN", f"{s['id']} {len(own_hits)} sentence(s) say “{own_hits[0]}” under reporting: {reporting}; the session was never there: attribute the scene to the record that holds it, or cut it")
            elif narrator == "absent":
                say("WARN", f"{s['id']} “{own_hits[0]}” with narrator: absent; set narrator: witness or attribute the words to the record")
            elif own_untagged:
                say("WARN", f"{s['id']} own-reporting paragraph without a quote or detail tag, e.g.: {own_untagged[0]}")
        if fp_hits:
            say("WARN", f"{s['id']} {len(fp_hits)} first-person sentence(s) with narrator: absent, e.g.: {fp_hits[0]}")
        if untag:
            say("WARN", f"{s['id']} {len(untag)} factual-looking sentence(s) on untagged paragraphs, e.g.: {untag[0]}")
        lens = [count_tokens(x, lang) for x in sents]
        bm["sentences"] = len(sents); bm["quotes"] = n_quotes
        bm["numbers"] = sum(len(FIG.findall(bare(p))) for p in s["paras"])
        bm["median"] = round(statistics.median(lens), 1) if lens else 0
        opens = []
        for x in sents:
            m0 = re.findall(r"^[\wÀ-ỹ]+", strip_spans(x))
            if m0:
                opens.append(m0[0].lower())
        for b in prof.get("but", []):
            if opens and opens.count(b) / len(opens) > 0.12:
                say("WARN", f"{s['id']} {opens.count(b) / len(opens):.0%} of sentences start with '{b}'; too much '{b}' is too much '{b}'")
        all_sents.extend(sents)
        if s["target"] and abs(s["target"] - words) > 0.3 * s["target"]:
            say("INFO", f"{s['id']} header says {s['target']} words, prose has {words}")
        per.append(bm)

    metrics["sections"] = per
    plan["words_by_section"] = [(c[0], c[1]) for c in cum]
    if a.plan:
        print("\n".join(lines))
        print("\nPlan summary: " + json.dumps(plan))
        if a.json:
            Path(a.json).parent.mkdir(parents=True, exist_ok=True)
            Path(a.json).write_text(json.dumps(dict(metrics=metrics, issues=issues, report=lines), ensure_ascii=False, indent=1))
        sys.exit(1 if any(x["level"] == "FAIL" for x in issues) else (3 if a.strict and issues else 0))

    # ---------- prose checks ----------
    T = metrics["totals"]
    T["words"] = all_words
    if target:
        drift = (all_words - target) / target
        say("PASS" if abs(drift) <= 0.10 else "WARN", f"length {all_words} words vs target {target:.0f} ({drift:+.0%})")
    pos, nut_end, first_turn, mids = 0, None, None, []
    for sid, w, t, p in cum:
        mids.append((pos + w / 2, sid))
        pos += w
        if p == "nut" and nut_end is None:
            nut_end = pos
        if t and first_turn is None:
            first_turn = (pos - w / 2) / all_words if all_words else 0
    limit = 0.15 if all_words >= 2500 else 0.20
    T["nut_ends_at"] = round((nut_end or 0) / all_words, 3) if all_words else None
    if nut_end is None:
        pass
    elif all_words and nut_end / all_words > limit:
        say("WARN", f"the nut ends at {nut_end / all_words:.0%} of the words; it must end by {limit:.0%}")
    else:
        say("PASS", f"the nut ends at {nut_end / all_words:.0%} of the words")
    refl = [yes(s, "reflection") for s in sections]
    n_parts = 3 if all_words >= 1500 else 2
    ok_parts = [any(refl[ids.index(sid)] and all_words * k / n_parts <= m < all_words * (k + 1) / n_parts for m, sid in mids) for k in range(n_parts)]
    if not all(ok_parts):
        say("WARN", "no reflection in " + ", ".join(f"part {k + 1}" for k, o in enumerate(ok_parts) if not o) + "; say why the reader is here once per stretch of action")
    else:
        say("PASS", f"a reflection in every {'third' if n_parts == 3 else 'half'} of the piece")
    if first_turn is not None and all_words >= 3000 and first_turn > 0.40:
        say("WARN", f"the first turn comes at {first_turn:.0%} of the words; one turn before 40 per cent")
    lens = [count_tokens(x, lang) for x in all_sents]
    if lens:
        med = statistics.median(lens)
        p90 = sorted(lens)[max(0, int(-(-0.9 * len(lens) // 1)) - 1)]
        sd = statistics.pstdev(lens)
        lo, hi = prof["median"]
        T.update(sentences=len(lens), median_sentence=med, p90_sentence=p90, sentence_sd=round(sd, 1))
        say("PASS" if lo <= med <= hi and p90 <= prof["p90"] else "WARN", f"sentence median {med:g} (aim {lo} to {hi}), one in ten over {p90} (aim under {prof['p90']})")
        if sd < 4:
            say("INFO", f"even rhythm: sentence length sd {sd:.1f}; mix short sentences with longer builds")
    body = " ".join(bare(p) for s in sections for p in s["paras"])
    outside = " ".join(strip_spans(x) for x in all_sents)
    low = outside.lower()
    soft = len(SOFT_SUPER.findall(low))
    if soft:
        say("INFO", f"{soft} 'only' or 'never': a checker reads each one against the record")
    hon = sorted({m for m in prof.get("honesty", []) if m in low})
    T["honesty_markers"] = hon
    need = 2 + all_words // 4000
    say("PASS" if len(hon) >= need else "WARN", f"honesty: {len(hon)} distinct markers ({', '.join(hon[:4])}), {need} expected at this length")
    if not [m for m in prof.get("attribution", []) if m in low]:
        say("WARN", "no attribution phrases ('said', 'wrote', 'according to'); let sources speak")
    T["own_reporting_phrases"] = sum(low.count(ph) for ph in prof.get("own", []))
    if all_words and outside.count("!") / all_words > 1 / 1000:
        say("INFO", f"{outside.count('!')} exclamation marks outside quotations in {all_words} words; the measured rate is about one per 1,300")
    if not is_cjk(lang):
        words_all = [w.lower() for w in re.findall(r"[^\W\d_]{7,}", strip_spans(body))]
        freq = {}
        for w in words_all:
            if w not in names:
                freq[w] = freq.get(w, 0) + 1
        rep = sorted(((w, c) for w, c in freq.items() if c >= 3), key=lambda x: -x[1])
        T["repeated_words"] = rep[:15]
        if rep:
            say("INFO", "the All, words of seven letters or more used three times or more: " + ", ".join(f"{w} ({c})" for w, c in rep[:12]) + "; keep the first, replace or cut the rest")
    fad = sorted({m.group(0).lower() for m in FAD.finditer(low)})
    if fad:
        say("WARN", "fad words or filler phrases: " + ", ".join(fad) + "; box them and replace or delete")
    inten = len(INTENS.findall(low))
    if all_words and inten / all_words > 3 / 1000:
        say("WARN", f"{inten} intensifiers (very, really, incredibly) in {all_words} words; more than 3 per 1,000")
    if sections[0]["paras"]:
        first = split_sentences(bare(sections[0]["paras"][0]), lang)
        narrative = (meta.get("genre") or "").strip().lower() in ("reported feature", "profile", "investigation", "explainer", "personal history", "essay (personal history)")
        if first and re.match(r"^(in \d{4}|\d{4}|(" + MONTHS + r") \d)", first[0], re.I):
            say("WARN" if narrative else "INFO", f"the lead starts with a date: {first[0][:60]}; a narrative piece opens on a moment, a person or a strange true sentence")
        if any(x in " ".join(sections[0]["paras"]).lower() for x in ("in recent years", "in today's society", "throughout history")):
            say("WARN", "the lead opens with a survey phrase (in recent years, in today's society, throughout history)")
    ending = meta.get("ending", "")
    if ending == "callback":
        shared = sorted(content_words(" ".join(sections[0]["paras"]), lang) & content_words(" ".join(sections[-1]["paras"]), lang))
        say("PASS" if len(shared) >= 2 else "WARN", ("the ending calls back the lead (" + ", ".join(shared[:4]) + ")") if len(shared) >= 2 else "ending: callback but the last section shares no content word with the lead")
    elif ending == "last word":
        say("PASS" if sections[-1]["paras"] and spans(sections[-1]["paras"][-1]) else "WARN", "the ending gives a source the last word" if sections[-1]["paras"] and spans(sections[-1]["paras"][-1]) else "ending: last word but the last paragraph has no quotation")
    if style_on and lang == "en":
        hits = {label: len(re.findall(pat, body + " " + headline + " " + dek)) for pat, label in STYLE}
        hits = {k: v for k, v in hits.items() if v}
        T["style"] = hits
        for label, n in hits.items():
            say("WARN", f"style: {label} ({n})")
        if not hits:
            say("PASS", "style sheet: clean")
    if a.packet and not a.plan:
        pd = Path(a.packet); pd.mkdir(parents=True, exist_ok=True)
        qlines = ["# Quotations, in order of appearance (written by the lint; for the checker)", "", "| id | section | speaker | date | words | locator | status | edits |", "|---|---|---|---|---|---|---|---|"]
        clines = ["# Claims, section by section (written by the lint; for the checker)", "", "Each block quotes a tagged paragraph of article.md, then lists what the files say under each tag. Grade A = two independent sources or one official record.", ""]
        seen = []
        for s in sections:
            blocks = []
            for p in s["paras"]:
                tags = [x for x in re.findall(r"[FQDN]\d+", p)]
                if not tags:
                    continue
                rows = ["", "> " + bare(p), "", "| tag | grade or kind | what the file says | source, date or locator |", "|---|---|---|---|"]
                for x in tags:
                    if x in ledger:
                        r = ledger[x]
                        rows.append(f"| {x} | {(r.get('confidence', '') or '?').strip()[:1].upper()} | {r.get('claim', '')} | {r.get('source', '')}; {r.get('date', '')} |")
                    elif x in qrows:
                        r = qrows[x]
                        rows.append(f"| {x} | quote | {r.get('words', '')} | {r.get('speaker', '')}, {r.get('date', '')}; {r.get('locator', '')} |")
                        if x not in seen:
                            seen.append(x)
                            qlines.append(f"| {x} | {s['id']} | {r.get('speaker', '')} | {r.get('date', '')} | {r.get('words', '')} | {r.get('locator', '')} | {r.get('status', '')} | {r.get('edits', '')} |")
                    elif x in drows:
                        r = drows[x]
                        rows.append(f"| {x} | detail | {r.get('the detail', '') or r.get('detail', '')} | {r.get('locator', '')}; {r.get('source', '')} |")
                    else:
                        rows.append(f"| {x} | ? | not in the files | |")
                blocks += rows
            if blocks:
                clines += ["", f"## {s['id']} | {s['title']}"] + blocks
        (pd / "claims.md").write_text("\n".join(clines).rstrip() + "\n", encoding="utf-8")
        (pd / "quotes.md").write_text("\n".join(qlines).rstrip() + "\n", encoding="utf-8")
        say("INFO", f"checking packet written to {pd}/claims.md ({len(seen)} quotations in quotes.md)")
    if a.clean:
        out = [smart(headline, lang), smart(dek, lang), ""]
        for k, s in enumerate(sections):
            if k:
                out += ["", "*", ""]
            out += [smart(bare(p), lang) for p in s["paras"]]
            out.append("")
        Path(a.clean).parent.mkdir(parents=True, exist_ok=True)
        Path(a.clean).write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
        say("INFO", f"clean copy written to {a.clean}")

    print("\n".join(lines))
    print("\nPer section (words, paragraphs, quotations, figures, median sentence; flags L lead N nut T turn R reflection E ending):")
    for b in per:
        s = sections[ids.index(b["id"])]
        flags = "".join(x for x, c in (("L", b["part"] == "lead"), ("N", b["part"] == "nut"), ("T", yes(s, "turn")), ("R", yes(s, "reflection")), ("E", b["part"] == "ending")) if c) or "-"
        print(f"  {b['id']} {b['words']:>5}w {b['paragraphs']:>3}p q{b['quotes']:<3} n{b['numbers']:<3} med={b['median']:<5} {flags:<5} | {b['title']}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(dict(metrics=metrics, issues=issues, report=lines), ensure_ascii=False, indent=1))
    if any(x["level"] == "FAIL" for x in issues):
        sys.exit(1)
    if a.strict and issues:
        sys.exit(3)


if __name__ == "__main__":
    main()
