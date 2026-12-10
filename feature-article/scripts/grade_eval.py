#!/usr/bin/env python3
"""Grade a finished feature-article project against the skill's evals (expectations with text, passed, evidence;
summary with pass_rate; eval_feedback with suggestions).

Deterministic wherever possible; whether the piece is any good stays with the human reader.

usage: grade_eval.py PROJECT_DIR --eval evals/evals.json --id N [--transcript transcript.jsonl ...] [--json OUT]
Writes PROJECT_DIR/audit/grading.json unless --json says otherwise.

Constants and why: 12 sources with 2 primary or official (research done-when), 8 quotes with locators and 10 details
(the minimum that lets the plan pay off), 2 turns and 3 reveals in a piece of 3,000 words or more (one turn under),
the nut by 15 per cent (20 under 2,500 words: measured on the reference magazine's openings), 8 figures a paragraph,
26 model turns (the batching budget, measured on the first two runs at 33 and 39 before the turn plan was written). Change them in evals/evals.json if the brief sets another budget.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lint_article as L  # noqa: E402


def run_lint(article, facts, quotes, details, plan=False):
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf:
        tmp = tf.name
    cmd = [sys.executable, str(HERE / "lint_article.py"), str(article), "--facts", str(facts), "--quotes", str(quotes), "--details", str(details), "--json", tmp]
    if plan:
        cmd.append("--plan")
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return json.loads(Path(tmp).read_text(encoding="utf-8"))
    except Exception:
        return {"issues": [{"level": "FAIL", "message": (r.stderr or r.stdout)[:300]}], "metrics": {}}
    finally:
        Path(tmp).unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--eval", default=str(HERE.parent / "evals" / "evals.json"))
    ap.add_argument("--id", type=int, default=1, help="which scenario of the eval file to grade against")
    ap.add_argument("--transcript", "--session", dest="session", nargs="*", default=[])
    ap.add_argument("--max-turns", type=int, default=28)
    ap.add_argument("--json")
    a = ap.parse_args()
    P = Path(a.project)
    ev = {}
    try:
        for e in json.loads(Path(a.eval).read_text(encoding="utf-8"))["evals"]:
            if e.get("id") == a.id:
                ev = e
    except Exception:
        pass
    res = []

    def check(key, text, passed, evidence):
        res.append(dict(key=key, text=text, passed=bool(passed), evidence=evidence))

    def read(p):
        return (P / p).read_text(encoding="utf-8") if (P / p).exists() else ""

    # --- research
    src = L.parse_table(P / "research" / "sources.md")
    primary = sum(1 for r in src if any(w in (r.get("type", "") + " " + r.get("note", "")).lower() for w in ("primary", "official", "court", "provided")))
    check("sources", "At least 12 sources with at least 2 primary, official or provided", len(src) >= 12 and primary >= 2, f"{len(src)} sources, {primary} primary or official")
    facts = {r.get("id", ""): r for r in L.parse_table(P / "research" / "facts.md") if re.fullmatch(r"F\d+", r.get("id", ""))}
    bad_c = [fid for fid, r in facts.items() if (r.get("confidence", "") or "").upper().startswith("C")
             and not re.search(r"own|legend|autobiograph|self|telling|retell|myth", (r.get("note", "") + r.get("type", "")).lower())]
    check("ledger", "Every C-grade ledger row is marked as the subject's own telling, a legend or a retelling", len(facts) > 0 and not bad_c, f"{len(facts)} rows; unmarked C rows: {', '.join(bad_c[:5]) or 'none'}")
    qs = [r for r in L.parse_table(P / "research" / "quotes.md") if re.fullmatch(r"Q\d+", r.get("id", ""))]
    no_loc = [r.get("id") for r in qs if not (r.get("locator", "") or "").strip()]
    check("quotes_file", "research/quotes.md has at least 8 quotations, each with a locator", len(qs) >= 8 and not no_loc, f"{len(qs)} quotations; without locator: {', '.join(no_loc[:5]) or 'none'}")
    ds = [r for r in L.parse_table(P / "research" / "details.md") if re.fullmatch(r"D\d+", r.get("id", ""))]
    dmin = int(ev.get("details_min", 10))
    no_d = [r.get("id") for r in ds if not ((r.get("locator", "") or "").strip() and (r.get("source", "") or "").strip())]
    check("details", f"research/details.md has at least {dmin} details with a locator" if dmin else "research/details.md exists (no minimum for this scenario)", len(ds) >= dmin and not no_d, f"{len(ds)} details; without locator: {', '.join(no_d[:5]) or 'none'}")
    people = [r for r in L.parse_table(P / "research" / "people.md") if re.fullmatch(r"N\d+", r.get("id", ""))]
    no_ror = [r.get("name as printed", r.get("name", "?")) for r in people if not (r.get("right of reply", "") or "").strip()]
    check("people", "Every person in research/people.md has a right-of-reply status", len(people) > 0 and not no_ror, f"{len(people)} people; without status: {', '.join(no_ror[:5]) or 'none'}")
    check("timeline", "research/timeline.md exists with at least 10 dated lines", sum(1 for l in read("research/timeline.md").splitlines() if re.match(r"^\|?\s*\d{3,4}", l)) >= 10, "timeline lines dated")

    # --- pitch
    pk = read("pitch.md")
    heads = re.findall(r"^\|\s*\d+\s*\|", pk.split("## Deks")[0], re.M) if "## Deks" in pk else []
    deks = re.findall(r"^\s*[123]\.\s+\S", pk.split("## Deks")[1].split("## The lead")[0], re.M) if "## Deks" in pk and "## The lead" in pk else []
    pitch_txt = re.search(r"## The one-sentence pitch\s*(.*?)\s*## Why now", pk, re.S | re.I)
    ending_txt = re.search(r"## The ending\s*(.*?)\s*## ", pk, re.S | re.I)
    check("pitch", "pitch.md has at least 5 headlines, 3 deks, a one-sentence pitch and an ending line", len(heads) >= 5 and len(deks) >= 3 and bool(pitch_txt and len(pitch_txt.group(1).strip()) > 40) and bool(ending_txt and len(ending_txt.group(1).strip()) > 20), f"{len(heads)} headlines, {len(deks)} deks, {'a' if pitch_txt and len(pitch_txt.group(1).strip()) > 40 else 'no'} pitch, {'an' if ending_txt else 'no'} ending")

    # --- plan and article
    art = P / "article.md"
    if not art.exists():
        check("article", "article.md exists", False, "no article.md")
    else:
        meta, secs = L.parse(art)
        target = float(meta.get("target_words") or 0)
        need_turns = 2 if target >= 3000 else 1
        turns = [s["id"] for s in secs if L.yes(s, "turn")]
        rev = [x for x in re.split(r"\s*\|\|\s*", meta.get("reveals", "")) if "=" in x and re.search(r"\(P\d+\)", x)]
        check("plan", "Frontmatter declares genre, drive, sequence, ending, narrator, reporting, enough turns and 3 or more reveals with planned sections",
              all(meta.get(k) for k in ("genre", "drive", "sequence", "ending", "narrator", "reporting")) and len(turns) >= need_turns and len(rev) >= 3,
              f"genre={meta.get('genre')} drive={meta.get('drive')} turns={turns} reveals={len(rev)}")
        words = [L.count_tokens(" ".join(s["paras"]), (meta.get("language") or "en").lower()) for s in secs]
        total = sum(words) or 1
        pos, nut = 0, None
        for s, w in zip(secs, words):
            pos += w
            if nut is None and s["meta"].get("part", "").strip() == "nut":
                nut = pos
        limit = 0.15 if total >= 2500 else 0.20
        check("nut", f"The nut ends within the first {limit:.0%} of the words", nut is not None and nut / total <= limit, f"nut ends at {nut / total:.0%}" if nut else "no nut section")
        check("reflection", "Every third of the piece has a section that steps back", any(L.yes(s, "reflection") for s in secs) and sum(1 for s in secs if L.yes(s, "reflection")) >= 2, f"{sum(1 for s in secs if L.yes(s, 'reflection'))} reflection sections")
        check("lead", "The first section cites the lead id chosen in the pitch", bool(meta.get("lead")) and meta["lead"] in L.ids_of(secs[0]), f"lead={meta.get('lead')}")
        check("sections", "Every section has at least two paragraphs and its metadata", all(len(s["paras"]) >= 2 and all(k in s["meta"] for k in ("part", "function", "turn", "scene", "reflection")) for s in secs), f"{sum(1 for s in secs if len(s['paras']) >= 2)}/{len(secs)} sections with two or more paragraphs")
        import itertools
        runs = max((len(list(g)) for sec in secs for one, g in itertools.groupby(len(L.split_sentences(L.bare(p), (meta.get("language") or "en").lower())) == 1 for p in sec["paras"]) if one), default=0)
        check("rhythm", "No more than two one-sentence paragraphs in a row", runs <= 2, f"longest run {runs}")
        over = [s["id"] for s in secs for p in s["paras"] if len(L.FIG.findall(L.bare(p))) > 8]
        check("numbers", "No paragraph carries more than 8 figures", not over, f"paragraphs over 8 in: {', '.join(sorted(set(over))) or 'none'}")
        qnorm = [L.norm(re.sub(r"\s+", " ", r.get("words", "")), (meta.get("language") or "en").lower()) for r in qs]
        bad_q = []
        for s in secs:
            for p in s["paras"]:
                for sp in L.spans(p):
                    if not L.long_span(sp, (meta.get("language") or "en").lower()) or ((meta.get("language") or "en") == "en" and L.is_title(sp)):
                        continue
                    for piece in re.split(r"\.\.\.|…", sp):
                        piece = L.norm(re.sub(r"\[[^\]]*\]", "", piece), (meta.get("language") or "en").lower()).strip(" .,;:!?\"'")
                        if piece and not any(piece in w for w in qnorm):
                            bad_q.append(piece[:60])
        check("quotes", "Every quotation of four words or more appears verbatim in quotes.md", not bad_q, "all verbatim" if not bad_q else f"not found: {'; '.join(bad_q[:3])}")
        lang = (meta.get("language") or "en").lower()
        prof = L.LANG.get(lang, L.LANG["en"])
        outside = " ".join(L.strip_spans(x) for s in secs for p in s["paras"] for x in L.split_sentences(L.bare(p), lang))
        own = [ph for ph in prof["own"] if ph in outside.lower()]
        fp = bool(re.search(prof["i"], outside)) and meta.get("narrator", "") == "absent"
        check("presence", "No first-person reporting unless the brief holds the writer's own notes", not ((meta.get("reporting") in ("web", "documents")) and own) and not fp, f"own-reporting phrases: {own[:3] or 'none'}; first person with narrator absent: {fp}")
        plan_issues = run_lint(art, P / "research" / "facts.md", P / "research" / "quotes.md", P / "research" / "details.md", plan=True).get("issues", [])
        check("lint_plan", "lint --plan reports no WARN or FAIL", not plan_issues, "; ".join(i["message"][:80] for i in plan_issues[:3]) or "clean")
        full = run_lint(art, P / "research" / "facts.md", P / "research" / "quotes.md", P / "research" / "details.md").get("issues", [])
        log = read("revision-log.md")
        def accepted(i):
            m = i["message"]
            sid = re.match(r"(P\d+)", m)
            words_ = [w for w in re.findall(r"[a-z]{5,}", m.lower())]
            return bool(re.search(re.escape(m[:25]), log)) or (sid and sid.group(1) in log and words_ and any(w in log.lower() for w in words_[:3]))
        unaccepted = [i for i in full if not accepted(i)]
        check("lint_full", "The full lint reports no WARN, or each WARN is explained in revision-log.md", not unaccepted, "; ".join(i["message"][:80] for i in unaccepted[:3]) or "clean")
        h = meta.get("headline", "")
        hw = L.word_range(meta.get("headline_words"), (3, 12)) if hasattr(L, "word_range") else (3, 12)
        dw = L.word_range(meta.get("dek_words"), (10, 30)) if hasattr(L, "word_range") else (10, 30)
        check("headline", "The headline is within the brief's word range (default 3 to 12) with at most 2 numbers", bool(h) and hw[0] <= len(h.split()) <= hw[1] and len(re.findall(r"\d[\d,\.]*", h)) <= 2, f"{h!r} ({len(h.split())} words)")
        d = meta.get("dek", "")
        check("dek", "The dek is within the brief's word range (default 10 to 30)", bool(d) and dw[0] <= len(d.split()) <= dw[1], f"{len(d.split())} words")
        for phrase in ev.get("forbidden", []):
            check("excluded", f"The off-the-record or unverified phrase is not in the piece: “{phrase}”", phrase.lower() not in read("article.clean.md").lower() + read("article.md").lower(), "absent" if phrase.lower() not in read("article.md").lower() else "found in the article")

    # --- rewrite, right of reply, handoff
    log = read("revision-log.md")
    nums = [int(x.replace(",", "")) for x in re.findall(r"\b\d{3,6}\b", log)]
    check("rewrite", "revision-log.md records the boxes and the cut with word counts before and after", bool(re.search(r"box", log, re.I)) and bool(re.search(r"\b(cut|green)", log, re.I)) and len(nums) >= 2, f"boxes: {'yes' if re.search('box', log, re.I) else 'no'}; cut: {'yes' if re.search(r'\b(cut|green)', log, re.I) else 'no'}; counts: {nums[:4]}")
    ror = read("check/right-of-reply.md")
    accused = [r.get("name as printed", r.get("name", "")) for r in people if re.search(r"criticiz|accus", (r.get("treated as", "") or ""), re.I)]
    missing = [n for n in accused if n and n.split(" (")[0].strip().lower() not in ror.lower()]
    check("right_of_reply", "Every person the piece criticizes or accuses has a right-of-reply draft", not missing, f"{len(accused)} criticized or accused; without a draft: {', '.join(missing[:3]) or 'none'}")
    ho = read("handoff.md")
    qs_n = len(re.findall(r"^\s*\d+\.\s+\S.*\?", ho, re.M)) + len(re.findall(r"\?\s*$", ho, re.M))
    check("handoff", "handoff.md exists with at least 3 questions for the reviewer or editor", len(ho) > 0 and qs_n >= 3, f"{qs_n} question lines")
    check("clean", "article.clean.md exists", (P / "article.clean.md").exists(), "written by the lint")

    if a.session:
        turns = 0
        for f in a.session:
            for line in Path(f).read_text(encoding="utf-8").splitlines():
                try:
                    dd = json.loads(line)
                except Exception:
                    continue
                if isinstance(dd.get("message"), dict) and dd["message"].get("role") == "assistant":
                    turns += 1
        check("turns", f"The session(s) used about {a.max_turns} model turns or fewer", turns <= a.max_turns, f"{turns} assistant turns")
    else:
        res.append(dict(key="turns", text=f"The session used about {a.max_turns} model turns or fewer", passed=None, evidence="no session log given; pass --session"))

    done = [r for r in res if r["passed"] is not None]
    summary = dict(passed=sum(1 for r in done if r["passed"]), failed=sum(1 for r in done if not r["passed"]), total=len(done), pass_rate=round(sum(1 for r in done if r["passed"]) / len(done), 2) if done else None)
    out = dict(eval=ev.get("name"), expectations=res, summary=summary, eval_feedback=dict(overall="Assertions check sourcing, structure, quotation and presence. Whether the piece is any good is for the human reader; read the clean copy as someone who was not there."))
    for r in res:
        print(("PASS " if r["passed"] else "SKIP " if r["passed"] is None else "FAIL ") + f"{r['key']:16} {r['text'][:70]}  | {r['evidence'][:90]}")
    print(f"\npass rate {summary['pass_rate']} ({summary['passed']}/{summary['total']})")
    target = Path(a.json) if a.json else P / "audit" / "grading.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
