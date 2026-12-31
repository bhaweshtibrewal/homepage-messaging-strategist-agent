"""first_screen.py on the invented sites, on hard pages and on a local server."""
import contextlib
import http.server
import importlib.util
import io
import pathlib
import tempfile
import threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "examples/site"
spec = importlib.util.spec_from_file_location("first_screen", ROOT / "skills/homepage-messaging-strategist-agent/scripts/first_screen.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)
LONG = "<p>" + "Plain words about bikes and parts for the people who repair them. " * 3 + "</p>"


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = fs.main([str(a) for a in args])
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue() + err.getvalue()


def page(body, folder, name="p.html", code="utf-8"):
    path = pathlib.Path(folder, name)
    path.write_bytes(body.encode(code))
    return path


def test_before_and_after():
    rivals = ["--against", SITE / "rival-one.html", SITE / "rival-two.html"]
    code, text = run(SITE / "before.html", "--what", "repair shop software", *rivals)
    assert code == 1 and "13 words" in text and "3 different buttons" in text and "any of them" in text and "'revenue'" in text, text
    code, text = run(SITE / "after.html", "--what", "repair shop software", *rivals)
    assert code == 0 and "photograph" in text and "2 of 2 rivals" in text, text


def test_page_that_needs_javascript_is_not_all_good():
    with tempfile.TemporaryDirectory() as d:
        code, text = run(page("<html><title>App</title><div id=root></div><script>var a='many words here and there'</script>", d))
        assert code == 2 and "without JavaScript" in text and "0 to fix" not in text
        assert run(page("", d, "e.html"))[0] == 2 and run(pathlib.Path(d, "gone.html"))[0] == 2


def test_unreadable_rivals_are_counted():
    with tempfile.TemporaryDirectory() as d:
        code, text = run(SITE / "after.html", "--against", SITE / "rival-one.html", pathlib.Path(d, "gone.html"))
        assert "1 of 2 rivals" in text and "NOT READ" in text
        assert run(SITE / "after.html", "--against", pathlib.Path(d, "gone.html"))[0] == 2


def test_hidden_menu_split_heading_and_entities():
    with tempfile.TemporaryDirectory() as d:
        text = run(page("<nav><h1>Menu</h1></nav><h1>Repair <span>any</span><br>bike &amp; trike</h1><div hidden>Secret</div>"
                        "<div style='display: none'>Old offer</div>" + LONG + "<input type=submit value='See a sample job'>", d))[1]
        assert "heading:  Repair any bike & trike" in text and "Secret" not in text and "Old offer" not in text and "Menu" not in text
        assert "buttons:  See a sample job" in text


def test_german_button_no_heading_and_other_encoding():
    with tempfile.TemporaryDirectory() as d:
        code, text = run(page("<meta charset='iso-8859-1'>" + LONG + "<p>Für Fahrräder</p><a class=btn>Mehr erfahren</a>", d, code="iso-8859-1"))
        assert code == 1 and "0 main headings" in text and "Mehr erfahren" in text, text
        code, text = run(page("<h1>Fahrradwerkstatt ohne Zettel</h1>" + LONG, d, code="utf-16"))
        assert "Fahrradwerkstatt ohne Zettel" in text


def test_address_on_this_machine():
    class Site(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            ok = self.path == "/"
            body = (SITE / "after.html").read_bytes()
            self.send_response(200 if ok else 403)
            self.send_header("Content-Type", "text/html; charset=utf-8" if ok else "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_):
            pass

    server = http.server.HTTPServer(("127.0.0.1", 0), Site)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{server.server_port}"
        assert run(base + "/")[0] == 0
        code, text = run(base + "/closed")
        assert code == 2 and "403" in text
    finally:
        server.shutdown()
        server.server_close()
