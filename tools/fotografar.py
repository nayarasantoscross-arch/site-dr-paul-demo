# -*- coding: utf-8 -*-
"""Fotografa o site de referência e o site novo (página inteira, computador e celular) e mede o que importa
para Google e IAs, direto do HTML renderizado. Saída: apresentacao/capturas/*.png e apresentacao/medicoes.json"""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "apresentacao" / "capturas"
SAIDA.mkdir(parents=True, exist_ok=True)
REF = "https://www.drajosielepneumologista.com.br/"
NOVO = "http://localhost:8792/"

ALVOS = [
    ("ref-home", REF, True), ("ref-post", REF + "embolia-pulmonar-e-grave/", True),
    ("novo-home", NOVO, True), ("novo-sobre", NOVO + "sobre-dr-paul-lynne-oliveira.html", False),
    ("novo-hipertensao", NOVO + "hipertensao-arterial.html", False), ("novo-artigo", NOVO + "pressao-13-por-8-e-normal.html", True),
    ("novo-cardio-prime", NOVO + "cardio-prime.html", False), ("novo-agendar", NOVO + "agendar.html", False),
    ("novo-imprensa", NOVO + "imprensa.html", False), ("novo-pronto-socorro", NOVO + "quando-procurar-pronto-socorro.html", False),
    ("novo-exames", NOVO + "exames-cardiologicos.html", False),
]

MEDIR = """() => {
  const q = s => [...document.querySelectorAll(s)];
  const ld = q('script[type="application/ld+json"]').flatMap(s => { try { const j = JSON.parse(s.textContent);
      const g = j['@graph'] || [j]; return g.map(n => [].concat(n['@type']).join('/')); } catch(e) { return ['(inválido)']; } });
  const txt = document.body.innerText;
  return {
    title: document.title, titleLen: document.title.length,
    description: (document.querySelector('meta[name=description]')||{}).content || null,
    canonical: (document.querySelector('link[rel=canonical]')||{}).href || null,
    robots: (document.querySelector('meta[name=robots]')||{}).content || null,
    ogImage: (document.querySelector('meta[property="og:image"]')||{}).content || null,
    lang: document.documentElement.lang,
    h1: q('h1').map(h => h.innerText.trim()).slice(0,3), h1Count: q('h1').length,
    h2: q('h2').length,
    jsonld: [...new Set(ld)],
    imgs: q('img').length, imgsSemAlt: q('img').filter(i => !i.getAttribute('alt')).length,
    linksVazios: q('a').filter(a => ['#',''].includes(a.getAttribute('href')||'')).length,
    lorem: (txt.match(/lorem ipsum/gi)||[]).length,
    palavras: txt.split(/\\s+/).length,
    temCRM: /CRM/.test(txt), temRQE: /RQE/.test(txt),
    temPrivacidade: /privacidade|LGPD/i.test(txt),
    temEmergencia: /192|pronto-socorro|SAMU/i.test(txt),
    temReferencias: /refer[êe]ncias/i.test(txt) && /doi\\.org|diretriz/i.test(document.body.innerHTML),
    temAutorData: !!document.querySelector('time'),
  };
}"""

medicoes = {}
with sync_playwright() as p:
    nav = p.chromium.launch()
    for nome, url, mobile in ALVOS:
        ctx = nav.new_context(viewport={"width": 1366, "height": 900}, locale="pt-BR")
        pg = ctx.new_page()
        pg.goto(url, wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2500)
        # rola até o fim para carregar imagens preguiçosas e contadores animados
        pg.screenshot(path=str(SAIDA / f"{nome}-pc-topo.png"))
        # janela da altura da página: dispara as animações de entrada (o site de referência esconde seções até rolar)
        pg.set_viewport_size({"width": 1366, "height": pg.evaluate("document.body.scrollHeight")})
        pg.wait_for_timeout(4000)
        medicoes[nome] = {"url": url, **pg.evaluate(MEDIR)}
        pg.screenshot(path=str(SAIDA / f"{nome}-pc.png"), full_page=True)
        ctx.close()
        if mobile:
            ctx = nav.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True, locale="pt-BR")
            pg = ctx.new_page()
            pg.goto(url, wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(2000)
            pg.screenshot(path=str(SAIDA / f"{nome}-celular-topo.png"))
            ctx.close()
        print("ok", nome)
    nav.close()
(RAIZ / "apresentacao" / "medicoes.json").write_text(json.dumps(medicoes, ensure_ascii=False, indent=1), encoding="utf-8")
