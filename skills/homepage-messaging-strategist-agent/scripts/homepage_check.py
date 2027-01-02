#!/usr/bin/env python3
"""Check a homepage message plan (JSON) or draft copy (text) against the homepage method.

Usage:
    python3 homepage_check.py plan plan.json [--json]
    python3 homepage_check.py copy draft.md [--page-type home|pricing|roadmap|compare|other]
                                            [--rivals "Name A,Name B"] [--third-person] [--json]

Exit codes: 0 = no findings, 1 = findings, 2 = nothing was checked: the input could not be read or has no text.
Standard library only. No network. Formats are in references/ and the worked example.
"""
from __future__ import annotations

import argparse
import json
import re
import sys

DEFAULTS = {"first_line_max": 10, "first_lines_max": 2, "blocks_min": 5, "blocks_max": 7, "can_do_min": 2,
            "can_do_max": 4, "sentence_max": 25}
ANSWERS = {"answered", "partly", "not"}
COLD_READ = {"about_me": "answered", "works_here": "partly", "next": "answered"}
DEPTHS = {"teach": "routine", "show": "try", "prove": "receipts"}
GRADES = ["measured", "seen", "said"]
KINDS = {"first", "routine", "try", "can-do", "receipts", "fit", "paths", "answers", "next"}
VAGUE_ACTIONS = {"learn more", "read more", "discover", "explore", "find out more", "click here", "get started now",
                 "get started", "start now", "submit"}
FAR_OUTCOMES = ["revenue", "profit", "growth", "roi", "valuation", "10x", "bottom line", "market share"]
ABSTRACT_VISUALS = ["illustration", "abstract", "stock photo", "stock image", "shapes", "gradient blob"]
HYPE = ["best", "world-class", "seamless", "revolutionary", "next-generation", "cutting-edge", "game-changing",
        "effortless", "supercharge", "unlock", "best-in-class", "#1", "number one", "world's first"]
FASHION = ["agentic", "ai-native", "copilot", "operating system", "unified platform"]
STATUS = ["coming soon", "early access", "beta", "waitlist", "not released"]
STATUS_OK = {"pricing", "roadmap"}


def _has(text: str, phrase: str) -> bool:
    pat = r"(?<![a-z0-9])" + re.escape(_plain(phrase)) + r"(?![a-z0-9])"
    return re.search(pat, _plain(text)) is not None


def _plain(text: str) -> str:
    """Lower case, single spaces and one kind of apostrophe."""
    return " ".join(str(text or "").replace(chr(0x2019), "'").lower().split())


def read_text(path: str) -> str:
    """UTF-8 with or without a byte order mark, or UTF-16 with one."""
    with open(path, "rb") as fh:
        raw = fh.read()
    return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")


def not_in_plan(plan: dict) -> list[str]:
    """Parts of a plan that are left out, so their rules could not run."""
    return [k for k in ("can_do", "pages", "segments", "campaigns") if not plan.get(k)]


def _words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9#'][A-Za-z0-9#'\-]*", text or "")


def check_plan(plan: dict, params: dict | None = None) -> list[dict]:
    """Return findings as {"where", "rule", "message"}."""
    p = dict(DEFAULTS)
    p.update(plan.get("params") or {})
    p.update(params or {})
    out: list[dict] = []

    def add(where: str, rule: str, message: str) -> None:
        out.append({"where": where, "rule": rule, "message": message})

    first = plan.get("first_screen") or {}
    lines = [str(x) for x in (first.get("lines") or []) if str(x).strip()]
    if not lines:
        add("first", "missing-lines", "the first screen needs at least one line of text")
    elif len(lines) > p["first_lines_max"]:
        add("first", "too-many-lines", f"{len(lines)} lines; keep {p['first_lines_max']} or fewer")
    for key in ("action", "after_click", "view"):
        if not str(first.get(key) or "").strip():
            add("first", f"missing-{key.replace('_', '-')}", f"the first screen needs '{key}'")
    n = len(_words(lines[0])) if lines else 0
    if n > p["first_line_max"]:
        add("first", "first-line-length", f"first line has {n} words; keep it to {p['first_line_max']} or fewer")
    shelf = str(plan.get("shelf_phrase") or "")
    if not shelf:
        add("plan", "missing-shelf-phrase", "set shelf_phrase from the Proof Card")
    elif not any(_has(x, shelf) for x in lines):
        add("first", "shelf-phrase-missing", f"'{shelf}' is not in the first screen's lines")
    action = first.get("action")
    if isinstance(action, list):
        add("first", "one-action", f"first screen has {len(action)} actions; keep one")
        action = action[0] if action else ""
    if str(action or "").strip().lower() in VAGUE_ACTIONS:
        add("first", "vague-action", f"'{action}' does nothing real; name the first step")
    if any(_has(first.get("view", ""), w) for w in ABSTRACT_VISUALS):
        add("first", "abstract-view", "show the real product, not an illustration")
    marks = first.get("cold_read") or {}
    for question, floor in COLD_READ.items():
        m = str(marks.get(question) or "").lower()
        if m not in ANSWERS:
            add("first", "cold-read-missing", f"mark '{question}' as answered, partly or not")
        elif m == "not":
            add("first", "back-to-proof-card", f"'{question}' is not answered; fix the Proof Card before the words")
        elif m == "partly" and floor == "answered":
            add("first", "must-be-answered", f"'{question}' must be answered on the first screen")

    blocks = plan.get("blocks") or []
    kinds = [str(b.get("kind") or "").lower() for b in blocks]
    for k in kinds:
        if k not in KINDS:
            add("blocks", "kind-value", f"'{k}' is not a block kind; use one of: " + ", ".join(sorted(KINDS)))
    if not (p["blocks_min"] <= len(blocks) <= p["blocks_max"]):
        add("blocks", "block-count", f"{len(blocks)} blocks; keep {p['blocks_min']} to {p['blocks_max']}")
    if kinds and kinds[0] != "first":
        add("blocks", "first-block", "the first block must be the first screen")
    if kinds and kinds[-1] != "next":
        add("blocks", "next-last", "the last block must be the next step")
    depth = str(plan.get("explain_depth") or "").lower()
    grade = str(plan.get("proof_grade") or "").lower()
    if depth not in DEPTHS:
        add("plan", "depth-value", "explain_depth must be teach, show or prove")
    elif len(kinds) > 1 and kinds[1] != DEPTHS[depth]:
        add("blocks", "depth-order", f"{depth} depth: the block after the first screen must be '{DEPTHS[depth]}'")
    if depth == "prove" and grade not in ("measured", "seen"):
        add("plan", "prove-needs-proof", "prove depth needs proof graded measured or seen; run the page at show")
    if "receipts" in kinds:
        if grade not in ("measured", "seen"):
            add("blocks", "receipts-too-thin", "a receipts block needs proof graded measured or seen")
        for b in blocks:
            if str(b.get("kind") or "").lower() != "receipts":
                continue
            for item in b.get("items") or []:
                if not str(item.get("source") or "").strip():
                    add("receipts", "receipt-source", f"receipt '{item.get('text', '?')}' has no source")
    if str(plan.get("turn_away") or "").strip() and "fit" not in kinds:
        add("blocks", "fit-needed", "the Proof Card names a turn-away; add the fit and limits block")
    if depth == "teach" and "try" in kinds and "can-do" in kinds and kinds.index("try") < kinds.index("can-do"):
        add("blocks", "teach-order", "teach depth: the can-do list goes above try it")

    if re.sub(r"[\s_]+", "-", str(plan.get("motion") or "").strip().lower()) == "self-serve":
        labels = {str(b.get("action")).strip().lower() for b in blocks if b.get("action")}
        labels.add(str(action or "").strip().lower())
        labels.discard("")
        if len(labels) > 1:
            add("blocks", "one-action", "self-serve homepage: use the same single action everywhere")

    pages = set(plan.get("pages") or [])
    home = []
    for i, c in enumerate(plan.get("can_do") or [], 1):
        text = str(c.get("can_now") or "").strip()
        where = f"can-do/{i}"
        for key in ("can_now", "how_soon"):
            if not str(c.get(key) or "").strip():
                add(where, f"missing-{key.replace('_', '-')}", f"capability line needs '{key}'")
        lives = c.get("lives_at") or []
        if not lives:
            add(where, "missing-lives-at", "say which pages carry the line")
        for pg in lives:
            if pages and pg not in pages:
                add(where, "page-missing", f"{pg} is not in the page list")
        if any(_has(text, f) for f in FAR_OUTCOMES):
            add(where, "far-outcome", "say what the reader can now do, not a distant business result")
        if "/" in lives:
            home.append(c)
            if not str(c.get("answers") or "").strip():
                add(where, "no-routine-step", f"'{text}' is on the homepage but answers no old-routine step")
    if plan.get("can_do") is not None and not (p["can_do_min"] <= len(home) <= p["can_do_max"]):
        add("can-do", "can-do-count", f"{len(home)} capability lines on the homepage; keep {p['can_do_min']} to "
            f"{p['can_do_max']}")
    steps = [str(c.get("answers")).strip().lower() for c in home if str(c.get("answers") or "").strip()]
    if len(steps) != len(set(steps)):
        add("can-do", "one-line-per-step", "each old-routine step gets one homepage line")
    for i, c in enumerate(plan.get("can_do") or [], 1):
        g = str(c.get("grade") or "").strip()
        if g and g.lower() not in GRADES:
            add(f"can-do/{i}", "grade-value", f"'{g}' is not a proof grade; use measured, seen or said")
    ranks = [GRADES.index(str(c.get("grade")).strip().lower()) for c in home if str(c.get("grade") or "").strip().lower() in GRADES]
    if ranks != sorted(ranks):
        add("can-do", "grade-order", "order homepage lines by proof grade: measured, then seen, then said")

    seg_page = {}
    people = plan.get("people")
    for s in plan.get("segments") or []:
        name, page = s.get("name"), s.get("page")
        seg_page[name] = page
        if name == people and page != "/":
            add(f"segment/{name}", "people-on-home", "the Proof Card's people get the homepage")
        if name != people and (not page or page == "/"):
            add(f"segment/{name}", "needs-page", "every other group gets its own page")
        elif page and page not in pages:
            add(f"segment/{name}", "page-missing", f"{page} is not in the page list")
    for c in plan.get("campaigns") or []:
        name, seg, page = c.get("name", "?"), c.get("segment"), c.get("page")
        want = seg_page.get(seg)
        if seg and seg_page and seg not in seg_page:
            add(f"campaign/{name}", "unknown-segment", f"'{seg}' is not in the segments, so its page could not be checked")
        if want and page != want:
            add(f"campaign/{name}", "campaign-page", f"links to {page}, not to its group's page {want}")
        elif page and pages and page not in pages:
            add(f"campaign/{name}", "page-missing", f"{page} is not in the page list")
    return out


def check_copy(text: str, page_type: str = "home", rivals: list[str] | None = None,
               third_person: bool = False, sentence_max: int = DEFAULTS["sentence_max"]) -> list[dict]:
    """Return findings for draft copy."""
    out: list[dict] = []
    lines = text.splitlines()

    def has(no: int, phrase: str) -> bool:
        """On this line, or starting on it and ending on the next one."""
        line, nxt = lines[no - 1], lines[no] if no < len(lines) else ""
        if _has(line, phrase):
            return True
        return bool(line.strip() and nxt.strip()) and " " in phrase.strip() and not _has(nxt, phrase) and _has(f"{line} {nxt}", phrase)

    def sentence_from(no: int) -> str:
        """The line plus the lines that go on in lower case, because a sentence can wrap. Empty for such a next line."""
        def goes_on(k):
            return 0 < k < len(lines) and re.match(r"\s*[a-z]", lines[k]) and re.search(r"[^\s.!?:]\s*$", lines[k - 1])
        if goes_on(no - 1):
            return ""
        end = no
        while goes_on(end):
            end += 1
        return " ".join(ln.strip() for ln in lines[no - 1:end])

    for no, line in enumerate(lines, 1):
        where = f"line {no}"
        if chr(0x2014) in line or chr(0x2013) in line:
            out.append({"where": where, "rule": "dash", "message": "replace the long dash with a full stop or comma"})
        if re.search(r"\w+, \w+(?: \w+)?, (and|or) \w+", line):
            out.append({"where": where, "rule": "list-comma", "message": "drop the comma before the last and/or"})
        for w in HYPE:
            if has(no, w):
                out.append({"where": where, "rule": "hype", "message": f"'{w}' is a claim nobody can check"})
        for w in FASHION:
            if has(no, w):
                out.append({"where": where, "rule": "fashion-word", "message": f"'{w}' blurs what the product is"})
        if page_type not in STATUS_OK:
            for w in STATUS:
                if has(no, w):
                    out.append({"where": where, "rule": "status-word",
                                "message": f"'{w}' belongs on pricing or roadmap pages only"})
        if page_type != "compare":
            for r in rivals or []:
                if r.strip() and has(no, r.strip()):
                    out.append({"where": where, "rule": "rival-name",
                                "message": f"'{r.strip()}' may only appear on comparison pages"})
        if third_person and re.search(r"(?<![a-z])(you|your|yours|yourself|yourselves)(?![a-z])", line.lower()):
            out.append({"where": where, "rule": "second-person", "message": "describe the audience in the third person"})
        for sentence in re.split(r"(?<=[.!?])\s+", sentence_from(no)):
            n = len(_words(sentence))
            if n > sentence_max:
                out.append({"where": where, "rule": "long-sentence",
                            "message": f"sentence has {n} words; keep it under {sentence_max}"})
    return out


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "homepage-messaging-strategist-agent"
CREW_KEYS = {'sentence_max': ('--sentence-max', 'copy'), 'rivals': ('--rivals', 'copy')}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(len(x) > 2 and flag.startswith(x.split("=")[0]) for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv: list[str] | None = None) -> int:
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="mode", required=True)
    a = sub.add_parser("plan")
    a.add_argument("path")
    a.add_argument("--json", action="store_true")
    b = sub.add_parser("copy")
    b.add_argument("path")
    b.add_argument("--page-type", default="home", choices=["home", "pricing", "roadmap", "compare", "other"])
    b.add_argument("--rivals", default="")
    b.add_argument("--third-person", action="store_true")
    b.add_argument("--sentence-max", type=int, default=DEFAULTS["sentence_max"])
    b.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        raw = read_text(args.path)
        if not _words(raw):
            raise ValueError(f"{args.path} has no text, so nothing was checked")
        if args.mode == "plan":
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise ValueError("top level must be an object")
            findings = check_plan(data)
            if not_in_plan(data):
                print(f"NOT CHECKED: the plan has no {', '.join(not_in_plan(data))}", file=sys.stderr)
        else:
            findings = check_copy(raw, args.page_type, re.split(r"[,;]", args.rivals) if args.rivals else [],
                                  args.third_person, args.sentence_max)
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(f"cannot read input: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for f in findings:
            print(f"{f['where']}: {f['rule']}: {f['message']}")
        print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
