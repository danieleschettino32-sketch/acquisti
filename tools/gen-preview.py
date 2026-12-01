#!/usr/bin/env python3
"""Builds the Claude preview page (no relays, room photos inlined) from index.html.
Usage: python3 tools/gen-preview.py OUT.html"""
import re, sys, base64, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "index.html").read_text()
style = s[s.index("<style>"):s.index("</style>") + 8]
body = s[s.index("<body>\n") + 6:s.rindex("</body>")]
m = re.search(r"@media \(prefers-color-scheme:dark\)\{:root\{(.*?)\}\}", style, re.S)
dark = m.group(1)
style = style.replace(m.group(0), '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){' + dark + '}}\n:root[data-theme="dark"]{' + dark + "}")
h = "@media (prefers-color-scheme:dark){header.top{background:var(--surface);color:var(--fg);border-bottom:1px solid var(--line)}}"
hd = "header.top{background:var(--surface);color:var(--fg);border-bottom:1px solid var(--line)}"
assert h in style
style = style.replace(h, '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) ' + hd + '}\n:root[data-theme="dark"] ' + hd)
style = style.replace("</style>", ".banner{background:var(--accent-soft);color:var(--fg);font-size:13px;padding-block:10px}\n</style>")
banner = ('<div class="banner"><div class="wrap" style="padding-block:0"><b>Anteprima.</b> Qui i siti dei negozi non si possono leggere: '
          'prezzo e foto del prodotto li inserisci tu. La versione completa è su danieleschettino32-sketch.github.io/acquisti</div></div>')
body = body.replace("<main>", banner + "\n<main>", 1)
sw = 'if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(()=>{});'
assert sw in body
body = body.replace(sw, "")
# The preview can't reach other sites: skip the relays and say so plainly
blocked = 'if (!got) setStatus("Il sito non ha permesso di leggere la pagina.'
assert blocked in body
body = body.replace(blocked, 'if (!got) setStatus("Questa è l\'anteprima dentro Claude e qui i siti non si possono leggere: foto e prezzo arrivano da soli solo nell\'app su danieleschettino32-sketch.github.io/acquisti. Qui inseriscili tu.", true); else if (false) setStatus("')
body = body.replace("async function fetchProduct(url){", "async function fetchProduct(url){ return null;")
body = body.replace('const KEY = "acquisti.v1";', 'const KEY = "acquisti.preview.v1";')
imgs = {p.stem: "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode() for p in (root / "img/ambienti").glob("*.jpg")}
a = "const ROOM_IMG = name => `img/ambienti/${name}.jpg`;"
assert a in body
body = body.replace(a, "const ROOM_DATA = " + __import__("json").dumps(imgs) + ";\nconst ROOM_IMG = name => ROOM_DATA[name] || \"\";")
out = '<title>I miei acquisti</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n' + style + "\n" + body
pathlib.Path(sys.argv[1]).write_text(out)
print("written", len(out))
