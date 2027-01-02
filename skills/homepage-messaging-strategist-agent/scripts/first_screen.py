#!/usr/bin/env python3
"""What a stranger reads first on a homepage, and which of those words no rival says.

    python3 first_screen.py https://your-site.example --against https://rival-one.example https://rival-two.example
    python3 first_screen.py saved-page.html --against rival-one.html rival-two.html
    python3 first_screen.py saved-page.html --what "repair shop software"

It reads the page as it arrives, without running JavaScript, like any machine that does not run it.
With an address it uses the network: one request per address you name. A redirect is followed on the same host only, with or without
www: for another one you get the new address and give it yourself. A saved page (Save as, "HTML only") needs none.
"First screen" is taken as everything from the first main heading to the next heading: a guess, open the page beside it.
The word comparison works in any language with spaces. The lists of empty words are English, the empty buttons are in seven
languages. It does not see pictures, videos or layout. It cannot tell whether a claim is true.
Exit 0: no finding. Exit 1: findings. Exit 2: your page could not be read, or no rival could.
"""
import argparse
import collections
import html.parser
import http.client
import ipaddress
import os
import re
import socket
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import homepage_check as rules  # noqa: E402

FIRST_MAX, SUB_MAX, BUTTONS_MAX, OWN_MIN = 10, 25, 2, 2  # our rules of thumb
EMPTY_BUTTONS = {
    "learn more", "read more", "discover", "explore", "find out more", "click here", "submit", "more", "get started", "start now",
    "mehr erfahren", "mehr", "weiterlesen", "jetzt starten", "loslegen", "en savoir plus", "découvrir", "commencer", "saber más",
    "más información", "empezar", "descubre más", "scopri di più", "inizia ora", "saiba mais", "começar", "meer informatie",
    "lees meer", "aan de slag"}
SKIP = {"script", "style", "noscript", "template", "svg", "nav", "footer", "iframe", "select"}
VOID = {"br", "img", "input", "meta", "link", "hr", "source", "wbr", "area", "base", "col", "embed", "track"}
BLOCK = {"p", "div", "li", "section", "article", "header", "main", "h1", "h2", "h3", "h4", "h5", "h6", "td", "blockquote", "figcaption", "button", "a", "form"}


class Refused(ValueError):
    """An address this script does not open or an answer it does not read."""


def _host(url):
    """(host without www., port). Refuses what is no plain http or https address."""
    parts = urllib.parse.urlsplit(url)
    if parts.scheme not in ("http", "https") or not re.fullmatch(r"[\w.:\[\]-]+", parts.netloc) or re.search(r"[\x00-\x20\x7f\\]", url):
        raise Refused(f"not opened, no plain http or https address: {url[:200]!r}")
    name = (parts.hostname or "").rstrip(".").removeprefix("www.")
    return (name if name.isascii() else name.encode("idna").decode()), parts.port or (443 if parts.scheme == "https" else 80)


def _public(address, *rest):
    """Connect to a name, but only when every address behind it is public. It connects to the address it has checked."""
    found = [i[4][0] for i in socket.getaddrinfo(*address, type=socket.SOCK_STREAM)]
    for ip in found:
        ip = ipaddress.ip_address(ip.split("%")[0])
        if not (getattr(ip, "ipv4_mapped", None) or ip).is_global:
            raise Refused(f"not opened, {address[0]} leads into a private network")
    for n, ip in enumerate(found, 1):
        try:
            return socket.create_connection((ip, address[1]), *rest)
        except OSError:
            if n == len(found):
                raise


class _Door(urllib.request.HTTPSHandler):
    local = False

    def _go(self, kind, req, **more):
        def made(host, **kw):
            conn = kind(host, **kw)
            if not self.local and req.host == urllib.parse.urlsplit(req.full_url).netloc:  # through a proxy the proxy looks up the name
                conn._create_connection = _public
            return conn
        return self.do_open(made, req, **more)

    def http_open(self, req):
        return self._go(http.client.HTTPConnection, req)

    def https_open(self, req):
        return self._go(http.client.HTTPSConnection, req, context=self._context)

    http_request = urllib.request.HTTPSHandler.https_request


def safe_get(url, named, agent, timeout=20, limit=50_000_000, hops=5):
    """(status, headers, body) of an address that a page, a robots.txt or a sitemap gave us. Only http and https and only the host the user
    named, with or without www., checked again after each redirect. Nothing in a private network, unless the user typed localhost
    or a number himself. At most limit bytes and 2 minutes. hops=0 gives a redirect back instead of following it."""
    home, port = _host(named)
    door, opener, end = _Door(), urllib.request.OpenerDirector(), time.monotonic() + 120
    door.local = home == "localhost" or home.replace(".", "").isdigit() or ":" in home
    opener.add_handler(urllib.request.ProxyHandler())
    opener.add_handler(door)
    for _ in range(hops + 1):
        host, at = _host(url)
        if host != home or at not in ((port,) if door.local else (port, 80, 443)):
            raise Refused(f"not opened, it is on another host than {home}: {url[:200]!r}")
        with opener.open(urllib.request.Request(url, headers={"User-Agent": agent}), timeout=timeout) as r:
            if hops and r.status in (301, 302, 303, 307, 308) and r.headers.get("location"):
                url = urllib.parse.urljoin(url, r.headers["location"])
                continue
            parts, size = [], 0
            while chunk := r.read1(65536):
                parts.append(chunk)
                size += len(chunk)
                if size > limit or time.monotonic() > end:
                    raise Refused(f"not read, larger than {limit // 1_000_000} MB" if size > limit else "not read, it took longer than 2 minutes")
            if r.length:
                raise Refused("not read, the answer broke off")
            return r.status, r.headers, b"".join(parts)
    raise Refused("not opened, too many redirects")


def clean(text):
    """Text from a page as one line without hidden characters or terminal codes, so it cannot write lines of its own."""
    return "".join(c for c in " ".join((text or "").split()) if c.isprintable())


class Page(html.parser.HTMLParser):
    """Lists (kind, text) in reading order. kind: h1, h2, text, button or link."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items, self.stack, self.now, self.title, self.skip = [], [], [], "", 0
        self.open = collections.Counter()  # open tags by name

    def kind(self):
        for tag, extra in reversed(self.stack):
            if tag == "title":
                return "title"
            if tag == "h1":
                return "h1"
            if tag in ("h2", "h3", "h4", "h5", "h6"):
                return "h2"
            if tag == "button" or (tag == "a" and extra):
                return "button"
            if tag == "a":
                return "link"
        return "text"

    def flush(self):
        text = clean("".join(self.now))
        self.now = []
        if text:
            kind = self.kind()
            if kind == "title":
                self.title = self.title or text
            elif self.items and self.items[-1][0] == kind == "h1":
                if len(self.items[-1][1]) < 5000:
                    self.items[-1] = ("h1", self.items[-1][1] + " " + text)
            else:
                self.items.append((kind, text))

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag in VOID:
            if tag == "br":
                self.now.append(" ")
            if tag == "input" and a.get("type") in ("submit", "button") and a.get("value") and not self.skip:
                self.flush()
                self.items.append(("button", clean(a["value"])))
            return
        hidden = "hidden" in a or a.get("aria-hidden") == "true" or re.search(r"display\s*:\s*none", a.get("style", ""))
        if tag in BLOCK or tag == "title":
            self.flush()
        looks = tag == "a" and (a.get("role") == "button" or re.search(r"btn|button|cta", a.get("class", ""), re.I))
        if len(self.stack) >= 500:  # no real page: do not let it cost time
            return
        off = tag in SKIP or bool(hidden)
        self.open[tag] += 1
        self.stack.append((tag, looks) if not off else (tag, "off"))
        self.skip += off

    def handle_endtag(self, tag):
        if not self.open[tag]:
            return
        if tag in BLOCK or tag == "title":
            self.flush()
        while self.stack:
            t, extra = self.stack.pop()
            self.open[t] -= 1
            self.skip -= extra == "off"
            if t == tag:
                break

    def handle_data(self, data):
        if not self.skip:
            self.now.append(data)


class Unreadable(ValueError):
    pass


def load(where):
    if re.match(r"https?://", where, re.I):
        host = urllib.parse.urlsplit(where).hostname
        try:
            status, headers, raw = safe_get(where, where, "Mozilla/5.0 (compatible; first-screen-check)")
            kind, code, raw = headers.get_content_type(), headers.get_content_charset(), raw[:5_000_000]
        except Refused as err:
            raise Unreadable(f"{host}: {clean(str(err))}. If you want that page, give its address yourself or save it") from None
        except (OSError, ValueError, http.client.HTTPException) as err:
            raise Unreadable(f"{host} could not be reached ({type(err).__name__})") from None
        if not 200 <= status < 300:
            raise Unreadable(f"{host} answered {status}. Save the page in your browser and give the file")
        if "html" not in kind:
            raise Unreadable(f"{host} sent {kind}, not a web page")
    else:
        try:
            with open(where, "rb") as handle:
                raw, code = handle.read(), None
        except OSError as err:
            raise Unreadable(f"{where}: {type(err).__name__}") from None
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        code = "utf-16"
    if not code:
        found = re.search(rb"charset=[\"']?([\w-]+)", raw[:3000])
        code = found.group(1).decode() if found else "utf-8"
    try:
        text = raw.decode(code, "replace")
    except (LookupError, UnicodeError):
        text = raw.decode("utf-8", "replace")
    page = Page()
    page.feed(text.lstrip("\ufeff"))
    page.close()
    page.flush()
    words = sum(len(t.split()) for _, t in page.items)
    if words < 15:
        raise Unreadable(f"{where}: only {words} words arrive without JavaScript. Open it in the browser, save the finished page and give the file. "
                         "A machine that does not run JavaScript gets nothing either")
    return page


def first_screen(page):
    kinds = [k for k, _ in page.items]
    start = kinds.index("h1") if "h1" in kinds else kinds.index("h2") if "h2" in kinds else 0
    out, seen = [page.items[start]], 0
    for kind, text in page.items[start + 1:]:
        seen += len(text.split())
        if kind in ("h1", "h2") and len(out) == 1 and kind != out[0][0] and (len(text.split()) >= 5 or text.rstrip()[-1:] in ".!?"):
            kind = "text"  # a tagline set as h2 straight under the heading is its line, not the next section
        elif kind in ("h1", "h2") or seen > 150:
            break
        out.append((kind, text))
    return out


def stems(text):
    return {w[:6]: w for w in re.findall(r"[^\W\d_]{3,}", text.lower())}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--against", nargs="+", default=[])
    ap.add_argument("--what", default="", help="the plain name of the thing, as a buyer would type it")
    args = ap.parse_args(argv)
    try:
        page = load(args.page)
    except Unreadable as err:
        print(f"first_screen: nothing was checked: {err}", file=sys.stderr)
        return 2
    screen, found = first_screen(page), []

    def add(what, fix):
        found.append(what)
        print(f"  FIX   {what}\n        {fix}")

    head = screen[0][1]
    lines = [t for k, t in screen[1:] if k == "text"]
    buttons = list(dict.fromkeys(t for k, t in screen[1:] if k == "button")) or list(dict.fromkeys(
        t for k, t in screen[1:] if k == "link" and len(t.split()) <= 5))
    print("A stranger reads first:")
    print(f"  heading:  {head}\n  line:     {lines[0] if lines else '(none)'}\n  buttons:  {' | '.join(buttons) or '(none)'}\n  browser tab and search result: {page.title or '(no title)'}\n")
    mains = [t for k, t in page.items if k == "h1"]
    if len(mains) != 1:
        add(f"{len(mains)} main headings (h1)", "One page, one main heading. The one above was taken")
    n = len(head.split())
    if n > FIRST_MAX:
        add(f"the heading has {n} words", f"{FIRST_MAX} or fewer. Move the second half into the line below")
    if not lines:
        add("no line under the heading", "Say what it is, for whom and how it works, in one sentence")
    elif len(re.split(r"(?<=[.!?])\s+", lines[0])[0].split()) > SUB_MAX:
        add(f"the first sentence under it is longer than {SUB_MAX} words", "Cut it into two")
    if not buttons:
        add("no button before the next heading", "One button that says what happens: 'Try it on a sample order'")
    if len(buttons) > BUTTONS_MAX:
        add(f"{len(buttons)} different buttons before the next heading", "One to act, at most one to look")
    for b in buttons:
        if re.sub(r"[^\w ]", "", b.lower()).strip() in EMPTY_BUTTONS:
            add(f"the button '{b}' does not say what happens", "Name the first real step and what it costs: 'See a finished invoice, no sign-up'")
    text = " ".join(t for _, t in screen)
    if args.what:
        missing = [w for s, w in stems(args.what).items() if s not in stems(text)]
        if missing:
            add(f"'{args.what}' is not said: {', '.join(missing)} missing", "A visitor must be able to say what this is after five seconds")
    for f in rules.check_copy("\n".join(t for _, t in screen)):
        if f["rule"] in ("hype", "fashion-word"):
            add(f["message"], "Replace it with something one can check: a number, a name, a step")
    for w in rules.FAR_OUTCOMES:
        if rules._has(text, w):
            add(f"'{w}' is far away from what one does here", "Say what the buyer can do on the first day")
    title = stems(page.title)
    if title and not set(title) & set(stems(head + " " + (lines[0] if lines else ""))):
        add("the search result and the heading share no word", "Whoever clicks there thinks it is the wrong page")

    read, skipped = [], []
    for where in args.against:
        try:
            read.append((where, load(where)))
        except Unreadable as err:
            skipped.append(str(err))
    if read:
        print("\nTheir first heading:")
        for where, other in read:
            print(f"  {where[:50]}: {first_screen(other)[0][1][:110]}")
        mine = stems(head + " " + " ".join(lines[:1]))
        whole = [stems(" ".join(t for _, t in o.items)) for _, o in read]
        heads = [stems(" ".join(t for _, t in first_screen(o))) for _, o in read]
        own = [w for s, w in mine.items() if not any(s in o for o in whole)]
        shared = [w for s, w in mine.items() if sum(s in o for o in heads) > len(heads) / 2]
        print(f"\nOnly you say (not found anywhere on the {len(read)} pages): {', '.join(own) or 'NOTHING'}")
        print(f"Most of you say on the first screen: {', '.join(shared) or 'nothing'}")
        if len(own) < OWN_MIN:
            add("with your logo covered, this could be any of them", "Put in what only you can say: whom you turn away, the odd step you remove, a number of your own")
    for s in skipped:
        print(f"  NOT READ: {s}")
    if args.against and not read:
        print("first_screen: no rival could be read, so nothing was compared", file=sys.stderr)
        return 2
    print(f"\n{len(found)} to fix. Compared with {len(read)} of {len(args.against)} rivals. Not checked: pictures, layout and whether it is true.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
