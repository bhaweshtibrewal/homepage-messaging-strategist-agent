"""Tests for scripts/homepage_check.py. Plain asserts, standard library only."""
import copy
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "homepage-messaging-strategist-agent" / "scripts" / "homepage_check.py"
_spec = importlib.util.spec_from_file_location("homepage_check", SCRIPT)
hc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hc)

ACTION = "Try it on a sample job"
GOOD = {
    "product": "Spokebench",
    "shelf_phrase": "repair shop software",
    "people": "Independent bike shops",
    "motion": "self-serve",
    "explain_depth": "show",
    "proof_grade": "seen",
    "turn_away": "chains with a central stock system",
    "first_screen": {
        "lines": ["Every bike job tracked, every part found fast",
                  "Repair shop software for bike shops. Snap a photo to find the part."],
        "action": ACTION,
        "after_click": "Opens a sample ticket. No sign-up.",
        "view": "real ticket screen with a photo lookup result",
        "cold_read": {"about_me": "answered", "works_here": "partly", "next": "answered"},
    },
    "blocks": [
        {"kind": "first", "action": ACTION},
        {"kind": "try"},
        {"kind": "can-do"},
        {"kind": "fit"},
        {"kind": "answers"},
        {"kind": "next", "action": ACTION},
    ],
    "can_do": [
        {"can_now": "Find the right part from a photo", "how_soon": "on day one", "lives_at": ["/", "/parts"],
         "answers": "guess the part", "grade": "seen"},
        {"can_now": "Text the customer when the bike is ready", "how_soon": "on day one", "lives_at": ["/"],
         "answers": "phone the customer", "grade": "seen"},
        {"can_now": "See every job on one board", "how_soon": "after setup", "lives_at": ["/"],
         "answers": "write a paper tag", "grade": "said"},
        {"can_now": "Pull the month's sales into one report", "how_soon": "after a week of use",
         "lives_at": ["/reports"], "answers": "", "grade": "said"},
    ],
    "pages": ["/", "/parts", "/reports", "/use/store-workshops", "/for/mobile-mechanics", "/docs"],
    "segments": [
        {"name": "Independent bike shops", "page": "/"},
        {"name": "Store workshops", "page": "/use/store-workshops"},
        {"name": "Mobile mechanics", "page": "/for/mobile-mechanics"},
    ],
    "campaigns": [
        {"name": "forum posts", "segment": "Independent bike shops", "page": "/"},
        {"name": "partner newsletter", "segment": "Store workshops", "page": "/use/store-workshops"},
    ],
}


def rules(plan, **kw):
    return [f["rule"] for f in hc.check_plan(plan, **kw)]


def test_good_plan_has_no_findings():
    assert hc.check_plan(GOOD) == []


def test_first_line_length_and_param():
    p = copy.deepcopy(GOOD)
    p["first_screen"]["lines"][0] = "One two three four five six seven eight nine ten eleven"
    assert "first-line-length" in rules(p)
    assert "first-line-length" not in rules(p, params={"first_line_max": 12})


def test_shelf_phrase_must_show():
    p = copy.deepcopy(GOOD)
    p["first_screen"]["lines"][1] = "For bike shops. Snap a photo to find the part."
    assert "shelf-phrase-missing" in rules(p)


def test_first_screen_needs_after_click_and_few_lines():
    p = copy.deepcopy(GOOD)
    p["first_screen"]["after_click"] = ""
    p["first_screen"]["lines"].append("A third line nobody reads.")
    found = rules(p)
    assert "missing-after-click" in found and "too-many-lines" in found


def test_cold_read_marks():
    p = copy.deepcopy(GOOD)
    p["first_screen"]["cold_read"]["about_me"] = "not"
    assert "back-to-proof-card" in rules(p)
    p["first_screen"]["cold_read"]["about_me"] = "partly"
    assert "must-be-answered" in rules(p)
    p = copy.deepcopy(GOOD)
    p["first_screen"]["cold_read"]["works_here"] = "partly"
    assert "must-be-answered" not in rules(p)


def test_vague_action():
    p = copy.deepcopy(GOOD)
    p["first_screen"]["action"] = "Learn more"
    p["blocks"][0]["action"] = p["blocks"][-1]["action"] = "Learn more"
    assert "vague-action" in rules(p)


def test_self_serve_one_action():
    p = copy.deepcopy(GOOD)
    p["blocks"][-1]["action"] = "Book a demo"
    assert "one-action" in rules(p)


def test_depth_sets_second_block():
    p = copy.deepcopy(GOOD)
    p["explain_depth"] = "teach"
    assert "depth-order" in rules(p)
    p["blocks"][1] = {"kind": "routine"}
    p["blocks"].insert(3, {"kind": "try"})
    p["blocks"].pop(4)
    assert "depth-order" not in rules(p)
    p["blocks"][2], p["blocks"][3] = p["blocks"][3], p["blocks"][2]
    assert "teach-order" in rules(p)


def test_prove_needs_measured_or_seen():
    p = copy.deepcopy(GOOD)
    p["explain_depth"] = "prove"
    p["blocks"][1] = {"kind": "receipts", "items": [{"text": "recorded run", "source": "run-01"}]}
    assert hc.check_plan(p) == []
    p["proof_grade"] = "said"
    found = rules(p)
    assert "prove-needs-proof" in found and "receipts-too-thin" in found
    p["proof_grade"] = "measured"
    p["blocks"][1]["items"].append({"text": "half the calls"})
    assert "receipt-source" in rules(p)


def test_turn_away_needs_fit():
    p = copy.deepcopy(GOOD)
    p["blocks"] = [b for b in p["blocks"] if b["kind"] != "fit"]
    assert "fit-needed" in rules(p)
    p["turn_away"] = ""
    assert "fit-needed" not in rules(p)


def test_can_do_lines():
    p = copy.deepcopy(GOOD)
    p["can_do"][3]["lives_at"] = ["/reports", "/"]
    found = rules(p)
    assert "no-routine-step" in found
    p = copy.deepcopy(GOOD)
    p["can_do"][0]["can_now"] = "Double your shop revenue"
    assert "far-outcome" in rules(p)
    p = copy.deepcopy(GOOD)
    p["can_do"][2]["grade"] = "measured"
    assert "grade-order" in rules(p)
    p = copy.deepcopy(GOOD)
    p["can_do"][1]["answers"] = "guess the part"
    assert "one-line-per-step" in rules(p)
    p = copy.deepcopy(GOOD)
    p["can_do"] = p["can_do"][:1]
    assert "can-do-count" in rules(p)
    p = copy.deepcopy(GOOD)
    p["can_do"][0]["how_soon"] = ""
    p["can_do"][0]["lives_at"] = ["/", "/nowhere"]
    found = rules(p)
    assert "missing-how-soon" in found and "page-missing" in found


def test_page_map():
    p = copy.deepcopy(GOOD)
    p["campaigns"][1]["page"] = "/"
    assert "campaign-page" in rules(p)
    p = copy.deepcopy(GOOD)
    p["segments"][2]["page"] = "/"
    assert "needs-page" in rules(p)


def test_block_count_first_and_last():
    p = copy.deepcopy(GOOD)
    p["blocks"] = p["blocks"][1:-1] + [{"kind": "paths"}, {"kind": "banner"}]
    found = rules(p)
    for r in ("first-block", "next-last", "kind-value"):
        assert r in found, r
    p["blocks"] = p["blocks"][:3]
    assert "block-count" in rules(p)


def test_copy_checks():
    text = ("Spokebench is seamless " + chr(0x2014) + " really.\n"
            "Track jobs, parts" + chr(44) + " and texts.\n"
            "Stock forecasting is coming soon.\n"
            "Better than Wrenchly for your shop.\n")
    found = [f["rule"] for f in hc.check_copy(text, rivals=["Wrenchly"], third_person=True)]
    for r in ("dash", "hype", "list-comma", "status-word", "rival-name", "second-person"):
        assert r in found, r
    assert "status-word" not in [f["rule"] for f in hc.check_copy(text, page_type="pricing")]
    assert "rival-name" not in [f["rule"] for f in hc.check_copy(text, page_type="compare", rivals=["Wrenchly"])]


def test_copy_long_sentence():
    long = " ".join(["word"] * 30) + "."
    assert [f["rule"] for f in hc.check_copy(long)] == ["long-sentence"]
    assert hc.check_copy(long, sentence_max=40) == []


def test_cli_exit_codes():
    with tempfile.TemporaryDirectory() as d:
        plan = pathlib.Path(d) / "plan.json"
        plan.write_text(json.dumps(GOOD), encoding="utf-8")
        bad = pathlib.Path(d) / "bad.json"
        bad.write_text("[1, 2", encoding="utf-8")
        draft = pathlib.Path(d) / "draft.md"
        draft.write_text("A plain line about repair shop software.\n", encoding="utf-8")
        run = lambda *a: subprocess.run([sys.executable, "-I", str(SCRIPT), *a], capture_output=True, text=True)
        assert run("plan", str(plan)).returncode == 0
        assert run("plan", str(bad)).returncode == 2
        assert run("copy", str(draft)).returncode == 0
        draft.write_text("The best tool.\n", encoding="utf-8")
        r = run("copy", str(draft), "--json")
        assert r.returncode == 1 and json.loads(r.stdout)[0]["rule"] == "hype"


def test_get_started_is_a_vague_action():
    for vague in ("Get started", "start now"):
        p = copy.deepcopy(GOOD)
        p["first_screen"]["action"] = vague
        assert "vague-action" in rules(p), vague
