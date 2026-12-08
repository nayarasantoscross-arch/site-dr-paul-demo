# -*- coding: utf-8 -*-
"""Confere todas as páginas contra o checklist (padrão do site da Manicura, 30/09, + Bíblia da Busca)."""
import re, json, sys, html
from pathlib import Path
from html.parser import HTMLParser

RAIZ = Path(__file__).resolve().parent.parent
PROIBIDOS = ["cura garantida", "garantido", "melhor cardiologista", "o melhor", "único em", "100%", "sem riscos", "resultado garantido"]


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0; self.links = []; self.imgs = []; self.ld = []; self._ld = False; self.texto = []; self.ids = set()

    def handle_starttag(self, t, a):
        a = dict(a)
        if "id" in a: self.ids.add(a["id"])
        if t == "h1": self.h1 += 1
        if t == "a": self.links.append(a.get("href"))
        if t == "img": self.imgs.append(a)
        if t == "script" and a.get("type") == "application/ld+json": self._ld = True; self.ld.append("")

    def handle_endtag(self, t):
        if t == "script": self._ld = False

    def handle_data(self, d):
        if self._ld: self.ld[-1] += d
        else: self.texto.append(d)


def meta(doc, nome, attr="name"):
    m = re.search(rf'<meta {attr}="{re.escape(nome)}" content="([^"]*)"', doc)
    return html.unescape(m.group(1)) if m else None


erros, avisos, linhas = [], [], []
paginas = sorted(RAIZ.glob("*.html"))
existentes = {p.name for p in paginas}
for p in paginas:
    doc = p.read_text(encoding="utf-8")
    L = Leitor(); L.feed(doc)
    titulo = html.unescape(re.search(r"<title>(.*?)</title>", doc).group(1))
    desc = meta(doc, "description") or ""
    e = []
    if len(titulo) > 60: e.append(f"title {len(titulo)} > 60")
    if not 140 <= len(desc) <= 160: e.append(f"description {len(desc)} fora de 140–160")
    if L.h1 != 1: e.append(f"{L.h1} H1")
    for k in ("canonical",):
        if f'rel="{k}"' not in doc: e.append("sem canonical")
    for k in ("og:title", "og:description", "og:image", "og:url"):
        if not meta(doc, k, "property"): e.append(f"sem {k}")
    og = RAIZ / "img" / "og" / (p.stem + ".jpg")
    if not og.exists(): e.append("og:image inexistente")
    for bloco in L.ld:
        try: json.loads(bloco)
        except Exception as ex: e.append(f"JSON-LD inválido: {ex}")
    for i in L.imgs:
        if "alt" not in i: e.append(f"img sem alt: {i.get('src')}")
        if not (i.get("width") and i.get("height")): e.append(f"img sem width/height: {i.get('src')}")
        if not (RAIZ / i["src"]).exists(): e.append(f"imagem 404: {i['src']}")
    for h in L.links:
        if h in (None, "", "#"): e.append(f"link vazio/#: {h!r}"); continue
        if h.startswith(("http", "mailto:", "tel:")): continue
        alvo, _, ancora = h.partition("#")
        alvo = alvo or p.name
        if alvo == "./": alvo = "index.html"
        if alvo not in existentes: e.append(f"link quebrado: {h}")
        elif ancora:
            alvo_doc = (RAIZ / alvo).read_text(encoding="utf-8")
            if f'id="{ancora}"' not in alvo_doc: e.append(f"âncora inexistente: {h}")
    texto = " ".join(L.texto).lower()
    for t in PROIBIDOS:
        if re.search(r"(?<!\w)"+re.escape(t)+r"(?!\w)", texto): e.append(f"termo proibido: {t}")
    entram = sum(1 for q in paginas if q != p and f'href="{p.name}"' in q.read_text(encoding="utf-8")) + (1 if p.name == "index.html" else 0)
    if entram == 0 and p.name != "404.html": e.append("página órfã (nenhum link interno chega nela)")
    tipos = sorted({n.get("@type") if isinstance(n.get("@type"), str) else "/".join(n.get("@type"))
                    for b in L.ld for n in json.loads(b).get("@graph", [])})
    linhas.append((p.name, len(titulo), len(desc), L.h1, entram, ", ".join(tipos)))
    for x in e: erros.append(f"{p.name}: {x}")

print(f"{'página':48} title desc h1 links-entrando  JSON-LD")
for n, t, d, h, en, tp in linhas:
    print(f"{n:48} {t:5} {d:4} {h:2} {en:5}  {tp}")
print()
print("ERROS:" if erros else "Nenhum erro.")
for x in erros: print(" -", x)
sys.exit(1 if erros else 0)
