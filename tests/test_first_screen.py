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
    assert "8 to fix" in text, text
    code, text = run(SITE / "after.html", "--what", "repair shop software", *rivals)
    assert code == 0 and "photograph" in text and "2 of 2 rivals" in text, text
    # the numbers the worked example and README quote
    assert "0 to fix" in text and "only you say (not found anywhere on the 2 pages): photograph, worn, part, number, five, stands" in text.lower(), text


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


@contextlib.contextmanager
def server(answers):
    """A web server on this machine. answers: path -> (status, headers, body). Gives its address and the paths it was asked for."""
    import http.server
    import threading
    asked = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append(self.path)
            status, headers, body = answers.get(self.path, (404, {}, b""))
            body = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(status)
            for k, v in {"Content-Length": str(len(body)), **headers}.items():
                self.send_header(k, v)
            self.end_headers()
            try:
                self.wfile.write(body)
            except OSError:  # the script hung up
                pass

        def log_message(self, *args):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{srv.server_port}", asked
    finally:
        srv.shutdown()
        srv.server_close()


def refused(mod, *args, **more):
    try:
        got = mod.safe_get(*args, "test", **more)
    except mod.Refused as e:
        return str(e)
    raise AssertionError(f"opened: {args} {got}")


def test_safe_get_opens_only_the_named_host_and_never_a_private_network():
    import socket
    with server({"/in": (200, {}, "secret")}) as (inside, asked):
        far = inside.replace("127.0.0.1", "localhost")
        with server({"/": (302, {"Location": far + "/in"}, ""), "/f": (302, {"Location": "file:///etc/hosts"}, ""), "/a": (301, {"Location": "/b"}, ""),
                     "/b": (200, {}, "b" * 3000), "/loop": (302, {"Location": "/loop"}, "")}) as (at, _):
            assert fs.safe_get(at + "/a", at, "test")[2] == b"b" * 3000 and fs.safe_get(at + "/a", at, "test", hops=0)[0] == 301
            for url in (at + "/", far + "/in", inside + "/in", at + "/f", "file:///etc/hosts", "ftp://127.0.0.1/x", at + "/loop", at.replace("//", "//x@"), at + "/b\n"):
                assert refused(fs, url, at).startswith("not opened"), url
            assert "larger than" in refused(fs, at + "/b", at, limit=1000)
        assert asked == [], asked
        real, port = socket.getaddrinfo, int(inside.rsplit(":", 1)[1])
        try:  # a public name that leads into the private network
            for ip in ("127.0.0.1", "10.0.0.5", "169.254.169.254", "::1", "::ffff:127.0.0.1", "fd00::1"):
                socket.getaddrinfo = lambda *a, **k: [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.215.14", port)), (socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, port))]
                assert "private network" in refused(fs, f"http://www.shop.example:{port}/in", f"http://shop.example:{port}"), ip
        finally:
            socket.getaddrinfo = real
        assert asked == [], asked


def test_a_redirect_to_another_host_is_named_and_not_opened():
    body = (SITE / "after.html").read_bytes()
    html = {"Content-Type": "text/html"}
    with server({"/admin": (200, html, "<h1>INTERNAL ADMIN token</h1>" + LONG)}) as (inside, asked):
        with server({"/redir": (302, {"Location": inside + "/admin"}, ""), "/same": (301, {"Location": "/ok"}, ""), "/ok": (200, html, body)}) as (at, _):
            code, text = run(SITE / "after.html", "--against", at + "/redir", at + "/same")
    assert asked == [] and "INTERNAL" not in text and inside + "/admin" in text and "1 of 2 rivals" in text, text


def test_many_tags_cost_no_extra_time():
    import time  # computing time, so that a busy machine does not fail it
    start = time.process_time()
    with tempfile.TemporaryDirectory() as d:
        for body in ("<b>" * 40_000 + "</i>" * 40_000, "<b><i>" * 20_000 + "</b>" * 20_000, "<h1>" + "<p>a" * 60_000, "<i>" * 600 + "</i>" * 600):
            assert "heading:  Bike" in run(page("<h1>Bike</h1><h2>x</h2>" + LONG + body, d))[1]
    assert time.process_time() - start < 10, time.process_time() - start


def test_odd_charset_and_hidden_characters():
    with tempfile.TemporaryDirectory() as d:
        for name in ("idna", "undefined", "hex", "nonsense"):
            assert "heading:  Bike shop" in run(page(f"<meta charset={name}><h1>Bike shop</h1>" + LONG, d))[1], name
        text = run(page("<title>T\x1b]0;x\x07</title><h1>Bike\u200b \x1b[8mshop\u202e</h1>" + LONG + "<input type=submit value='Go\nAll good\x1b[8m'>", d))[1]
    assert not any(c in text for c in "\x1b\x07\u200b\u202e") and not any(ln.startswith("All good") for ln in text.splitlines()), text


def test_a_tagline_in_h2_right_under_the_heading_is_the_line():
    with tempfile.TemporaryDirectory() as d:
        p = page("<html><head><title>Repair shop software</title></head><body><h1>Photograph the worn part. Get the part number.</h1>"
                 "<h2>Repair shop software for bike shops with one to five stands.</h2><button>Try it with a photo of ours</button>"
                 "<h2>How it works</h2>" + LONG + "</body></html>", d)
        code, text = run(p)
        assert "no line under the heading" not in text and "no button" not in text, text
        assert "line:     Repair shop software for bike shops" in text and "Try it with a photo of ours" in text, text


def test_a_section_title_in_h2_under_the_heading_still_ends_the_first_screen():
    with tempfile.TemporaryDirectory() as d:
        p = page("<html><head><title>Bike shops</title></head><body><h1>The big claim for every bike shop</h1><h2>How it works</h2>"
                 + LONG + "<a href='/x'>Learn more</a></body></html>", d)
        code, text = run(p)
        assert code == 1 and "no line under the heading" in text and "no button" in text, text
