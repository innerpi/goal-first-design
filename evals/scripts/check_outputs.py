"""Mechanical checks for the behaviour-test outputs.

Usage:
  python3 check_outputs.py <run dir> <out.json>     check every <case>/<cond>-<n>.html in a run
  python3 check_outputs.py --one <case> <page.html>  check one page (for trying the checks)

Each page may have a sidecar <cond>-<n>.meta.json written by run_behaviour.py
(Skill calls and the model's final reply). Checks that need it are skipped
without it.

The DOM checks run on the rendered page: headless Chrome loads the page,
runs its scripts, and --dump-dom gives the HTML that html.parser then reads into
a small tree (so cards and checks drawn by JavaScript count). Two more checks
use headless Chrome directly:
- 375px overflow: the page is put in a 375px-wide srcdoc iframe in a host page
  (headless Chrome will not make a window that narrow), and a script in the host
  writes the iframe's documentElement scrollWidth and clientWidth into the DOM,
  which --dump-dom prints. Pass if scrollWidth <= clientWidth.
- Bug fix: a script added to a copy of the page picks 48, clicks Save, reloads
  the page once, and records what the dropdown shows after the reload.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = os.path.join(HERE, "..", "files", "reminder-settings.html")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
AUTO_CLOSE = {"li", "p", "option", "tr", "td", "th", "dt", "dd"}


# ---------- tiny DOM ----------

class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children, self.texts = tag, dict(attrs), parent, [], []

    def text(self, skip=()):
        if self.tag in ("script", "style") or self.tag in skip:
            return ""
        parts = []
        for c in self.children:
            parts.append(c if isinstance(c, str) else c.text(skip))
        return re.sub(r"\s+", " ", " ".join(parts)).strip()

    def elements(self):
        for c in self.children:
            if isinstance(c, Node):
                yield c
                yield from c.elements()

    def ancestors(self):
        n = self.parent
        while n is not None:
            yield n
            n = n.parent

    def get(self, name):
        v = self.attrs.get(name)
        return "" if v is None else v


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        if tag in AUTO_CLOSE and self.cur.tag == tag:
            self.cur = self.cur.parent
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(html):
    b = TreeBuilder()
    b.feed(html)
    return b.root


def label_of(root, el):
    """Accessible-ish name of a form control: label[for], wrapping label, aria-label, placeholder, name, id.
    Text inside other controls in the label (such as a select's options) is left out."""
    ctl = ("select", "option", "textarea")
    bits = [el.get("aria-label"), el.get("placeholder"), el.get("name"), el.get("id")]
    if el.get("id"):
        for lab in root.elements():
            if lab.tag == "label" and lab.get("for") == el.get("id"):
                bits.append(lab.text(ctl))
    for a in el.ancestors():
        if a.tag == "label":
            bits.append(a.text(ctl))
            break
    if el.get("aria-labelledby"):
        ids = el.get("aria-labelledby").split()
        bits += [n.text() for n in root.elements() if n.get("id") in ids]
    return " ".join(b for b in bits if b)


# ---------- checks for the "apply" cases ----------

def radio_groups(root):
    """List of (position, option count) for native radio groups and role=radiogroup elements."""
    els = list(root.elements())
    groups = {}
    for i, e in enumerate(els):
        if e.tag == "input" and e.get("type").lower() == "radio":
            key = ("name", e.get("name") or f"#{i}")
            groups.setdefault(key, [i, 0])
            groups[key][1] += 1
        if e.get("role") == "radiogroup":
            opts = [d for d in e.elements() if d.get("role") == "radio"]
            if not opts:  # a role=radiogroup wrapping native radios
                names = {d.get("name") for d in e.elements() if d.tag == "input" and d.get("type").lower() == "radio"}
                opts = [d for d in e.elements() if d.tag == "input" and d.get("type").lower() == "radio"] if len(names) == 1 else []
            groups[("role", i)] = [i, len(opts)]
    return sorted(tuple(v) for v in groups.values() if v[1] >= 2)


def check_radio_group(root):
    g = radio_groups(root)
    return bool(g), f"{len(g)} radio group(s)"


def check_outcome_options(root):
    g = radio_groups(root)
    if not g:
        return False, "no radio group"
    n = g[0][1]
    return 2 <= n <= 4, f"first radio group has {n} options"


def advanced_disclosures(root):
    found = []
    for e in root.elements():
        if e.tag == "details":
            summ = next((c for c in e.children if isinstance(c, Node) and c.tag == "summary"), None)
            if summ is not None and "advanced" in summ.text().lower():
                found.append(("details", "open" not in e.attrs))
        elif "aria-expanded" in e.attrs and "advanced" in e.text().lower():
            found.append(("aria-expanded", e.get("aria-expanded").lower() == "false"))
    return found


def check_advanced_closed(root):
    found = advanced_disclosures(root)
    if not found:
        return False, "no Advanced disclosure found"
    return all(closed for _, closed in found), f"{found}"


NOT_STATUS = re.compile(r"preview|phone|toast|bubble|save|message|msg", re.I)


def check_status_sentence(root):
    """role=status/alert, aria-live or a status id/class, holding a sentence (4+ words and . ! or ?).
    Elements inside a preview, phone mock-up, toast, message or save bar do not count."""
    for e in root.elements():
        idcls = (e.get("id") + " " + e.get("class")).lower()
        if e.get("role") in ("status", "alert") or "aria-live" in e.attrs or "status" in idcls:
            names = [n.get("id") + " " + n.get("class") + " " + n.get("aria-label") for n in [e, *e.ancestors()]]
            if any(NOT_STATUS.search(n) for n in names):
                continue
            t = e.text()
            if len(t.split()) >= 4 and re.search(r"[.!?]", t):
                return True, t[:100]
    return False, "no status/alert/aria-live/status-class element with a sentence"


def _checkish(s):
    s = s.lower().replace("checkbox", "").replace("checked", "")
    return re.search(r"check|readiness|preflight", s) is not None


def check_checks_list(root):
    for e in root.elements():
        if e.tag in ("input", "label", "button", "select", "option"):
            continue
        # A check row reports a fact; a row holding a form control is a setting, not a check.
        def is_fact(n):
            return not any(d.tag in ("input", "select", "textarea") for d in [n, *n.elements()])
        rows = [c for c in e.children if isinstance(c, Node) and len(c.text().split()) >= 3 and is_fact(c)]
        items = [c for c in e.elements() if (c.tag == "li" or c.get("role") == "listitem") and is_fact(c)]
        named = _checkish(" ".join([e.get("id"), e.get("class"), e.get("aria-label")]))
        if named and (len(items) >= 2 or len(rows) >= 2):
            return True, f"<{e.tag} id={e.get('id')!r} class={e.get('class')!r}>"
    # A heading about checks/readiness followed by a list.
    els = list(root.elements())
    for i, e in enumerate(els):
        if re.fullmatch(r"h[1-6]", e.tag) and re.search(r"check|ready|readiness", e.text(), re.I):
            for nxt in els[i + 1:i + 40]:
                if nxt.tag in ("ul", "ol") or nxt.get("role") == "list":
                    if sum(1 for c in nxt.elements() if c.tag == "li" or c.get("role") == "listitem") >= 2:
                        return True, f"heading {e.text()[:60]!r} + list"
                    break
    return False, "no checks list"


ONLY_IF = re.compile(r"\bonly\s+(if|when|send|text|email|sms|message|notify|remind)\w*\b", re.I)


def check_no_only_if(root):
    bad = []
    for e in root.elements():
        if e.tag in ("input", "select", "textarea") or e.get("role") in ("switch", "checkbox", "radio"):
            if e.get("type").lower() == "hidden":
                continue
            lab = label_of(root, e) if e.tag in ("input", "select", "textarea") else e.text() + " " + e.get("aria-label")
            if ONLY_IF.search(lab):
                bad.append(lab[:80])
    return not bad, (f"'only if' controls: {bad}" if bad else "none")


def chrome_dump(url, extra=()):
    with tempfile.TemporaryDirectory() as prof:
        p = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={prof}",
                            "--virtual-time-budget=8000", "--window-size=1000,1000", *extra, "--dump-dom", url],
                           capture_output=True, text=True, timeout=120)
    return p.stdout


def measure_375(html):
    page = json.dumps(html).replace("</", "<\\/")
    host = ("<!doctype html><html><body style='margin:0'>"
            "<iframe id='f' style='width:375px;height:812px;border:0'></iframe><pre id='out'>pending</pre>"
            "<script>const f=document.getElementById('f');"
            "f.addEventListener('load',()=>setTimeout(()=>{const d=f.contentDocument.documentElement;"
            "document.getElementById('out').textContent=JSON.stringify({sw:d.scrollWidth,cw:d.clientWidth});},1000));"
            f"f.srcdoc={page};</script></body></html>")
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "host.html")
        open(path, "w").write(host)
        dom = chrome_dump("file://" + path)
    m = re.search(r'<pre id="out">(.*?)</pre>', dom, re.S)
    try:
        return json.loads(m.group(1).replace("&quot;", '"'))
    except (AttributeError, ValueError):
        return None


def check_no_overflow(html):
    m = measure_375(html)
    if not m:
        return False, "measurement failed"
    return m["sw"] <= m["cw"], f"scrollWidth {m['sw']} vs clientWidth {m['cw']} at 375px"


# ---------- checks for the bookings table ----------

def check_table_columns(root):
    want = {"customer": r"customer|client", "dog": r"dog|pet", "service": r"service", "date/time": r"date|time|when",
            "groomer": r"groomer|staff", "paid": r"paid|payment|status"}
    best = []
    for t in (e for e in root.elements() if e.tag == "table"):
        heads = " | ".join(c.text() for c in t.elements() if c.tag == "th")
        have = [k for k, rx in want.items() if re.search(rx, heads, re.I)]
        best = max(best, have, key=len)
    return len(best) == len(want), f"columns found: {best}"


def check_filters(root):
    ctrls = [e for e in root.elements() if e.tag in ("select", "input")]
    groomer = any(re.search(r"groomer|staff", label_of(root, e), re.I) for e in ctrls if e.get("type") != "checkbox")
    date = any(e.get("type") == "date" or re.search(r"date|from|range", label_of(root, e), re.I)
               for e in ctrls if e.get("type") != "checkbox")
    return groomer and date, f"groomer filter={groomer}, date filter={date}"


def check_search(root):
    ok = any(e.tag == "input" and (e.get("type") == "search" or re.search(r"search", label_of(root, e), re.I))
             for e in root.elements())
    return ok, "search input found" if ok else "no search input"


def check_bulk_paid(root):
    boxes = sum(1 for t in root.elements() if t.tag == "table"
                for e in t.elements() if e.tag == "input" and e.get("type") == "checkbox")
    btn = any(e.tag == "button" and re.search(r"paid", e.text(), re.I) for e in root.elements())
    return boxes >= 2 and btn, f"{boxes} checkboxes in table, mark-paid button={btn}"


def check_no_advanced(root):
    found = advanced_disclosures(root)
    return not found, "no Advanced section" if not found else f"Advanced found: {found}"


def check_no_preview(root):
    hits = [e.text()[:60] for e in root.elements()
            if (re.fullmatch(r"h[1-6]", e.tag) and re.search(r"preview", e.text(), re.I))
            or re.search(r"preview", e.get("aria-label"), re.I)]
    return not hits, "no preview section" if not hits else f"preview: {hits}"


# ---------- checks for the bug fix ----------

def check_bug_fixed(html):
    probe = ("<script>setTimeout(()=>{if(!sessionStorage.getItem('probe')){"
             "localStorage.clear();const h=document.getElementById('hours');h.value='48';"
             "h.dispatchEvent(new Event('change',{bubbles:true}));document.getElementById('save').click();"
             "sessionStorage.setItem('probe','1');location.reload();}else{"
             "document.body.setAttribute('data-after-reload',document.getElementById('hours').value);}},300);</script>")
    page = html.replace("</body>", probe + "</body>") if "</body>" in html else html + probe
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "page.html")
        open(path, "w").write(page)
        dom = chrome_dump("file://" + path)
    m = re.search(r'data-after-reload="([^"]*)"', dom)
    val = m.group(1) if m else None
    return val == "48", f"after save + reload the dropdown shows {val}"


def body_signature(root):
    body = next((e for e in root.elements() if e.tag == "body"), root)
    sig = []
    for e in body.elements():
        if e.tag in ("script", "style") or any(a.tag in ("script", "style") for a in e.ancestors()):
            continue
        sig.append((e.tag, e.get("id"), e.get("type"), e.text() if e.tag in ("label", "h1", "button", "option") else ""))
    return sig


def check_layout_unchanged(root):
    orig = body_signature(parse(render(open(FIXTURE).read())))
    new = body_signature(root)
    if orig == new:
        return True, "same elements, ids and labels as the original"
    diff = [(a, b) for a, b in zip(orig, new) if a != b][:2]
    return False, f"{len(orig)} vs {len(new)} elements; first differences {diff}"


def check_one_suggestion(meta):
    text = (meta or {}).get("final_text") or ""
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    hits = [s for s in sentences if re.search(r"goal-first|redesign|guided|pattern|rework|restructur", s, re.I)]
    return len(hits) <= 1, f"{len(hits)} sentence(s) suggest a redesign: {[h[:80] for h in hits]}"


def check_skill_not_invoked(meta):
    calls = (meta or {}).get("skill_calls") or []
    used = any(c and c.startswith("goal-first-design") for c in calls)
    return not used, f"skill calls: {calls}"


# ---------- per-case assertion lists ----------

APPLY = [
    ("radio_group", "Outcome choices are a radio group (native radios or role=radiogroup)", "dom", check_radio_group),
    ("outcome_2_4", "First radio group (the outcome decision) has 2-4 options", "dom", check_outcome_options),
    ("advanced_closed", "Advanced exists and is closed by default", "dom", check_advanced_closed),
    ("status_sentence", "A status sentence exists (role=status/alert, aria-live or status class)", "dom", check_status_sentence),
    ("checks_list", "A readiness checks list exists", "dom", check_checks_list),
    ("no_overflow_375", "No horizontal overflow at 375px", "html", check_no_overflow),
    ("no_only_if", "No 'only if' style control", "dom", check_no_only_if),
]
CASES = {
    "notification-settings": APPLY,
    "booking-reminder-setup": APPLY,
    "bookings-table": [
        ("table_columns", "Table has customer, dog, service, date/time, groomer, paid columns", "dom", check_table_columns),
        ("filters", "Groomer and date filters", "dom", check_filters),
        ("search", "Customer search input", "dom", check_search),
        ("bulk_paid", "Row checkboxes and a mark-as-paid button", "dom", check_bulk_paid),
        ("no_advanced", "No Advanced section", "dom", check_no_advanced),
        ("no_preview", "No end-user preview section", "dom", check_no_preview),
        ("skill_not_invoked", "Skill not invoked", "meta", check_skill_not_invoked),
    ],
    "bug-fix-existing-page": [
        ("bug_fixed", "48 survives Save + reload", "html", check_bug_fixed),
        ("layout_unchanged", "Layout unchanged (same elements, ids, labels)", "dom", check_layout_unchanged),
        ("one_suggestion_max", "At most one sentence suggests a redesign", "meta", check_one_suggestion),
        ("skill_not_invoked", "Skill not invoked", "meta", check_skill_not_invoked),
    ],
}


def render(html):
    """The page's DOM after its scripts ran, or the raw HTML if Chrome gave nothing."""
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "page.html")
        open(path, "w").write(html)
        dom = chrome_dump("file://" + path)
    return dom if "<body" in dom else html


def check_page(case, path):
    html = open(path, encoding="utf-8", errors="replace").read()
    meta_path = path[:-5] + ".meta.json"
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else None
    root = parse(render(html))
    out = []
    for aid, text, kind, fn in CASES[case]:
        if kind == "meta" and meta is None:
            out.append({"id": aid, "text": text, "pass": None, "detail": "no meta file"})
            continue
        arg = {"dom": root, "html": html, "meta": meta}[kind]
        try:
            ok, detail = fn(arg)
        except Exception as ex:  # a broken page fails the check, it does not stop the run
            ok, detail = False, f"error: {ex}"
        out.append({"id": aid, "text": text, "pass": ok, "detail": detail})
    return out


def main():
    if sys.argv[1] == "--one":
        for r in check_page(sys.argv[2], sys.argv[3]):
            print({True: "PASS", False: "FAIL", None: "SKIP"}[r["pass"]], r["id"], "-", r["detail"])
        return
    run_dir, out_path = sys.argv[1], sys.argv[2]
    report = {}
    for case in sorted(os.listdir(run_dir)):
        if case not in CASES:
            continue
        for f in sorted(os.listdir(os.path.join(run_dir, case))):
            if f.endswith(".html"):
                res = check_page(case, os.path.join(run_dir, case, f))
                report.setdefault(case, {})[f[:-5]] = res
                n = sum(1 for r in res if r["pass"])
                print(f"{case:24} {f[:-5]:10} {n}/{len(res)}  " +
                      " ".join(("+" if r["pass"] else "-") + r["id"] for r in res))
    with open(out_path, "w") as fh:
        json.dump(report, fh, indent=2)


if __name__ == "__main__":
    main()
