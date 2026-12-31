"""Hard inputs that once gave a false "0 finding(s)"."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills/homepage-messaging-strategist-agent/scripts"))
import homepage_check as hc  # noqa: E402


def run(mode, body, *args):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "in.txt")
        if body is not None:
            p.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = hc.main([mode, str(p), *args, "--profile", str(pathlib.Path(d, "none"))])
        return code, out.getvalue()


def rules(text, **kw):
    return [f["rule"] for f in hc.check_copy(text, **kw)]


def test_no_text_is_exit_2():
    for mode, body in (("copy", None), ("copy", ""), ("copy", "\n---\n"), ("plan", ""), ("plan", "[]"), ("plan", '{"params": {"blocks_min": "five"}}'),
                       ("plan", '{"first_screen": "x"}')):
        code, text = run(mode, body)
        assert code == 2 and "cannot read input" in text, (mode, body, text)


def test_phrase_over_two_lines_is_found_once():
    found = hc.check_copy("Plan with a tool that is number\none for teams.\nMade by Acme\nTools here.", rivals=["Acme Tools"])
    assert [(f["where"], f["rule"]) for f in found] == [("line 1", "hype"), ("line 3", "rival-name")], found
    assert rules("The world’s first planner.") == ["hype"] and rules("It is coming  soon.") == ["status-word"]
    assert rules("Known for number\n\none thing.") == []


def test_long_sentence_over_two_lines():
    half = "the team can see every open task on one page"
    assert rules(f"Today {half} and\n{half} and\n{half}.") == ["long-sentence"]
    assert rules("\n".join(["Plan the week with your team"] * 8)) == []


def test_rivals_with_semicolons():
    code, text = run("copy", "Better than Acme.\n", "--rivals", "Beta; Acme")
    assert code == 1 and "rival-name" in text, text


def test_plan_words_that_are_not_known():
    plan = {"can_do": [{"can_now": "x", "how_soon": "now", "lives_at": ["/"], "answers": "a", "grade": "proven"}], "motion": "Self serve",
            "first_screen": {"action": "Start"}, "blocks": [{"kind": "next", "action": "Book"}],
            "segments": [{"name": "A", "page": "/a"}], "campaigns": [{"name": "c", "segment": "B", "page": "/b"}]}
    found = [f["rule"] for f in hc.check_plan(plan)]
    for rule in ("grade-value", "unknown-segment", "one-action"):
        assert rule in found, (rule, found)


def test_parts_missing_from_a_plan_are_named():
    code, text = run("plan", json.dumps({"shelf_phrase": "x"}).encode("utf-8-sig"))
    assert code == 1 and "NOT CHECKED: the plan has no can_do, pages, segments, campaigns" in text, text
