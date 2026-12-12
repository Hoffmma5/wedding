"""Build the Czech, Portuguese and German pages from the English ones.

    python tools/make_lang.py        (make_pages.py runs it at the end)

For every English page (index.html and the generated inner pages) it writes
cs/<page>.html, pt/<page>.html and de/<page>.html:

  - <html lang="…">, and <base href="/"> so css/, js/, assets/ and the data
    the scripts fetch keep working from the language folder;
  - the texts from tools/i18n.py (BLOCKS first, then every text node and
    alt / title / aria-label / placeholder / meta text);
  - links between pages go to the same language (cs/program.html, cs/);
  - og:url points at the language's own address.

Every page, English included, gets hreflang links to its other languages.
It fails if a translation is never used, and lists any English text left
over, so a new or changed English text can't slip through unnoticed.
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from i18n import TEXT, BLOCKS, KEEP  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://marekandpaulo.com/"
LANGS = ["cs", "pt", "de"]
PAGES = ["index", "program", "accommodation", "travel", "weather", "location", "map", "rsvp"]
PAGE_RE = "|".join(PAGES)

TEXT_ATTRS = ("alt", "title", "aria-label", "placeholder")
META_TEXT = re.compile(r'<meta\s+(?:name="description"|property="og:(?:title|description|image:alt)")\s+content="([^"]*)"')


def norm(s):
    return " ".join(html.unescape(s).replace(" ", " ").split())


def esc(s, quote=False):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;") if quote else s


def url_for(lang, page):
    file = "" if page == "index" else page + ".html"
    return SITE + ("" if lang == "en" else lang + "/") + file


def hreflang_block(page):
    links = [f'<link rel="alternate" hreflang="{l}" href="{url_for(l, page)}">' for l in ["en"] + LANGS]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{url_for("en", page)}">')
    return "  <!-- hreflang -->\n  " + "\n  ".join(links) + "\n  <!-- /hreflang -->\n"


def with_hreflang(src, page):
    src = re.sub(r"  <!-- hreflang -->\n.*?<!-- /hreflang -->\n", "", src, flags=re.S)
    return src.replace("</head>", hreflang_block(page) + "</head>", 1)


# texts that come from the translated BLOCKS (already in the right language)
BLOCK_TEXT = {norm(t) for b in BLOCKS for tr in b[1:] for t in re.split(r"<[^>]+>", tr) if t.strip()}


class Translator:
    def __init__(self, lang):
        self.i = LANGS.index(lang)
        self.lang = lang
        self.used, self.blocks_used, self.left = set(), set(), {}

    def text(self, raw, where):
        key = norm(raw)
        if key in TEXT:
            self.used.add(key)
            lead = raw[: len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            return lead + esc(TEXT[key][self.i]) + trail
        if re.search(r"[A-Za-z]{2}", key) and key not in KEEP and key not in BLOCK_TEXT:
            self.left.setdefault(key, where)
        return raw

    def attr(self, m, where):
        key = norm(m.group(3))
        if key in TEXT:
            self.used.add(key)
            return m.group(1) + m.group(2) + '="' + esc(TEXT[key][self.i], True) + '"'
        if re.search(r"[A-Za-z]{2}", key) and key not in KEEP:
            self.left.setdefault(key, where)
        return m.group(0)

    def tag(self, t, where):
        t = re.sub(r'(\s)(' + "|".join(TEXT_ATTRS) + r')="([^"]*)"', lambda m: self.attr(m, where), t)
        if t.startswith("<meta"):
            m = META_TEXT.match(t)
            if m:
                key = norm(m.group(1))
                if key in TEXT:
                    self.used.add(key)
                    t = t.replace(m.group(1), esc(TEXT[key][self.i], True))
                elif key not in KEEP:
                    self.left.setdefault(key, where)
            t = re.sub(r'(property="og:url" content=")' + re.escape(SITE) + r'(?:(' + PAGE_RE + r')\.html)?"',
                       lambda m: m.group(1) + SITE + self.lang + "/" + (m.group(2) + ".html" if m.group(2) and m.group(2) != "index" else "") + '"', t)
        # links between pages stay in this language
        t = re.sub(r'(\shref=")(' + PAGE_RE + r')\.html((?:#[^"]*)?)"',
                   lambda m: m.group(1) + self.lang + "/" + ("" if m.group(2) == "index" else m.group(2) + ".html") + m.group(3) + '"', t)
        return t

    def page(self, src, page):
        for block in BLOCKS:
            if block[0] in src:
                src = src.replace(block[0], block[1 + self.i])
                self.blocks_used.add(block[0])
        src = src.replace('<html lang="en">', f'<html lang="{self.lang}">', 1)
        src = src.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  <base href="/">', 1)
        out, skip = [], None
        for part in re.split(r"(<[^>]+>)", src):
            if part.startswith("<"):
                low = part[:8].lower()
                if skip and low.startswith("</" + skip):
                    skip = None
                elif not skip and (low.startswith("<script") or low.startswith("<style")):
                    skip = "script" if low.startswith("<script") else "style"
                out.append(part if part.startswith("<!--") else self.tag(part, page))
            elif skip or not part.strip():
                out.append(part)
            else:
                out.append(self.text(part, page))
        return script_accents("".join(out))


# The handwritten font (Beth Ellen) has no č ř š ž ě ň ť ď ů: in a script
# heading such a letter becomes its plain letter with the accent drawn on top
# (css .acc-hc / .acc-kr), and the heading keeps the real word for screen readers.
ACC = {"č": "c", "ř": "r", "š": "s", "ž": "z", "ě": "e", "ň": "n", "ť": "t", "ď": "d", "ů": "u"}


def script_accents(html):
    def fix(m):
        open_tag, text, close = m.group(1), m.group(3), m.group(4)
        if not any(c in ACC for c in text):
            return m.group(0)
        drawn = "".join(f'<span class="acc-{"kr" if c == "ů" else "hc"}" aria-hidden="true">{ACC[c]}</span>'
                        if c in ACC else c for c in text)
        return f'{open_tag[:-1]} aria-label="{text}">{drawn}{close}'
    return re.sub(r'(<(h1|h2|h3|p)\b[^>]*class="[^"]*\bscript\b[^"]*"[^>]*>)([^<]*)(</\2>)', fix, html)


def main():
    pages = {p: (ROOT / f"{p}.html").read_text(encoding="utf-8") for p in PAGES}
    # English pages: hreflang links only
    for p, src in pages.items():
        new = with_hreflang(src, p)
        if new != src:
            (ROOT / f"{p}.html").write_text(new, encoding="utf-8", newline="")
        pages[p] = new
    problems = []
    for lang in LANGS:
        tr = Translator(lang)
        (ROOT / lang).mkdir(exist_ok=True)
        for p, src in pages.items():
            (ROOT / lang / f"{p}.html").write_text(tr.page(src, p), encoding="utf-8", newline="")
        unused = set(TEXT) - tr.used
        unused_blocks = [b[0][:60] for b in BLOCKS if b[0] not in tr.blocks_used]
        if unused or unused_blocks:
            problems.append(f"{lang}: translations never used: {sorted(unused)} {unused_blocks}")
        for key, where in tr.left.items():
            problems.append(f"{lang}: still in English on {where}.html: {key!r}")
    print(f"make_lang: {len(PAGES)} pages x {len(LANGS)} languages")
    if problems:
        print("\n".join(problems[:60]))
        sys.exit(1)


if __name__ == "__main__":
    main()
