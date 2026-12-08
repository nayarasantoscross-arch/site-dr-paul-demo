# -*- coding: utf-8 -*-
"""Gera o site estático do Dr. Paul Lynne Oliveira a partir de tools/conteudo.py.

Uso:  python tools/gerar.py            (versão de demonstração: faixa + noindex)
      python tools/gerar.py --final    (sem faixa, indexável — só depois dos dados reais)

Saída: arquivos .html na raiz, sitemap.xml, robots.txt, llms.txt, manifest e imagens OG.
"""
import json, sys, os, html, datetime, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
import conteudo as C  # noqa: E402

FINAL = "--final" in sys.argv
HOJE = datetime.date(2026, 12, 8).isoformat()
D = os.environ.get("SITE_BASE", C.DOMINIO).rstrip("/")  # demo no GitHub Pages: SITE_BASE=https://<conta>.github.io/<repo>


def url(slug):
    return f"{D}/" if slug == "index" else f"{D}/{slug}.html"


def href(slug):
    return "./" if slug == "index" else f"{slug}.html"


def esc(t):
    return html.escape(t, quote=True)


def limpar(t):
    """Texto puro (sem tags nem marcadores de pendência) para meta e JSON-LD."""
    t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(t).strip()


# ---------- JSON-LD ----------
def no_medico():
    p = {
        "@type": "Person",
        "@id": f"{D}/#dr-paul",
        "name": C.MEDICO["nome"],
        "honorificPrefix": "Dr.",
        "jobTitle": "Cardiologista",
        "url": url("sobre-dr-paul-lynne-oliveira"),
        "image": f"{D}/img/og/sobre-dr-paul-lynne-oliveira.jpg",
        "knowsAbout": C.MEDICO["temas"],
        "worksFor": {"@id": f"{D}/#consultorio"},
        "knowsLanguage": ["pt-BR"],
    }
    if C.MEDICO.get("crm"):
        p["identifier"] = [{"@type": "PropertyValue", "propertyID": "CRM-SP", "value": C.MEDICO["crm"]}]
    if C.MEDICO.get("sameAs"):
        p["sameAs"] = C.MEDICO["sameAs"]
    return p


def no_consultorio():
    c = {
        "@type": ["Physician", "MedicalClinic"],
        "@id": f"{D}/#consultorio",
        "name": C.SITE_NOME,
        "url": f"{D}/",
        "logo": f"{D}/img/logo-escuro.png",
        "image": f"{D}/img/og/index.jpg",
        "medicalSpecialty": "Cardiovascular",
        "isAcceptingNewPatients": True,
        "founder": {"@id": f"{D}/#dr-paul"},
        "address": {"@type": "PostalAddress", "addressLocality": "São Paulo", "addressRegion": "SP", "addressCountry": "BR"},
        "areaServed": {"@type": "City", "name": "São Paulo"},
        "availableService": [{"@type": "MedicalProcedure", "name": s["nome"], "url": url(s["slug"])} for s in C.SERVICOS],
    }
    for k in ("telephone", "priceRange"):
        if C.CONSULTORIO.get(k):
            c[k] = C.CONSULTORIO[k]
    return c


def no_site():
    return {"@type": "WebSite", "@id": f"{D}/#site", "url": f"{D}/", "name": C.SITE_NOME,
            "alternateName": C.SITE_ALT, "inLanguage": "pt-BR", "publisher": {"@id": f"{D}/#consultorio"}}


def migalhas_ld(pg):
    itens = [{"@type": "ListItem", "position": i + 1, "name": limpar(n), "item": url(s)} for i, (n, s) in enumerate(pg["migalhas"])]
    return {"@type": "BreadcrumbList", "@id": url(pg["slug"]) + "#migalhas", "itemListElement": itens}


def faq_ld(pg):
    return {"@type": "FAQPage", "@id": url(pg["slug"]) + "#faq", "mainEntity": [
        {"@type": "Question", "name": limpar(q), "acceptedAnswer": {"@type": "Answer", "text": limpar(r)}} for q, r in pg["faq"]]}


def pagina_ld(pg):
    tipo = pg.get("tipo", "pagina")
    base = {"@id": url(pg["slug"]) + "#pagina", "url": url(pg["slug"]), "name": limpar(pg["titulo"]),
            "description": limpar(pg["descricao"]), "inLanguage": "pt-BR", "isPartOf": {"@id": f"{D}/#site"},
            "breadcrumb": {"@id": url(pg["slug"]) + "#migalhas"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": f"{D}/img/og/{pg['slug']}.jpg", "width": 1200, "height": 630},
            "datePublished": pg.get("publicado", HOJE), "dateModified": pg.get("revisado", HOJE)}
    if tipo == "artigo":
        base.update({"@type": "BlogPosting", "headline": limpar(pg["h1"]), "author": {"@id": f"{D}/#dr-paul"},
                     "publisher": {"@id": f"{D}/#consultorio"}, "mainEntityOfPage": url(pg["slug"]),
                     "image": f"{D}/img/og/{pg['slug']}.jpg", "reviewedBy": {"@id": f"{D}/#dr-paul"},
                     "lastReviewed": pg.get("revisado", HOJE)})
        if pg.get("sobre"):
            base["about"] = {"@type": "MedicalCondition", "name": pg["sobre"]}
    elif tipo == "medico":
        base.update({"@type": "MedicalWebPage", "audience": {"@type": "Patient"}, "author": {"@id": f"{D}/#dr-paul"},
                     "reviewedBy": {"@id": f"{D}/#dr-paul"}, "lastReviewed": pg.get("revisado", HOJE)})
        if pg.get("sobre"):
            base["about"] = {"@type": "MedicalCondition", "name": pg["sobre"]}
        if pg.get("procedimento"):
            base["about"] = {"@type": "MedicalProcedure", "name": pg["procedimento"]}
    elif tipo == "perfil":
        base.update({"@type": "ProfilePage", "mainEntity": {"@id": f"{D}/#dr-paul"}})
    elif tipo == "contato":
        base.update({"@type": "ContactPage", "about": {"@id": f"{D}/#consultorio"}})
    elif tipo == "colecao":
        base.update({"@type": "CollectionPage"})
    elif tipo == "faq":
        base.update({"@type": "FAQPage"})
    else:
        base.update({"@type": "WebPage"})
    if pg.get("refs"):
        base["citation"] = [{"@type": "ScholarlyArticle", "name": r["titulo"], "url": r["url"]} for r in pg["refs"]]
    return base


def jsonld(pg):
    grafo = [pagina_ld(pg), migalhas_ld(pg), no_site(), no_consultorio(), no_medico()]
    if pg.get("faq") and pg.get("tipo") != "faq":
        grafo.append(faq_ld(pg))
    if pg.get("tipo") == "faq":
        grafo[0]["mainEntity"] = faq_ld(pg)["mainEntity"]
    return json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, indent=1)


# ---------- HTML ----------
MENU = [("Sobre", "sobre-dr-paul-lynne-oliveira"), ("Atendimento", "atendimento"), ("Exames", "exames-cardiologicos"),
        ("Condições", "condicoes-cardiologicas"), ("Blog", "blog"), ("Imprensa", "imprensa"), ("Consultório", "consultorio")]


def cabeca(pg):
    t, d = limpar(pg["titulo"]), limpar(pg["descricao"])
    og_t = limpar(pg.get("og_titulo", pg["h1"]))
    robots = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" if FINAL else "noindex, nofollow"
    img = f"{D}/img/og/{pg['slug']}.jpg"
    tipo_og = "article" if pg.get("tipo") == "artigo" else ("profile" if pg.get("tipo") == "perfil" else "website")
    extra_art = ""
    if tipo_og == "article":
        extra_art = (f'\n  <meta property="article:published_time" content="{pg.get("publicado", HOJE)}">'
                     f'\n  <meta property="article:modified_time" content="{pg.get("revisado", HOJE)}">'
                     f'\n  <meta property="article:author" content="{url("sobre-dr-paul-lynne-oliveira")}">')
    pre = ""
    if pg.get("lcp"):
        pre = f'\n  <link rel="preload" as="image" href="{pg["lcp"]}" fetchpriority="high">'
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(t)}</title>
  <meta name="description" content="{esc(d)}">
  <link rel="canonical" href="{url(pg['slug'])}">
  <meta name="robots" content="{robots}">
  <meta name="author" content="{C.MEDICO['nome']}">
  <link rel="alternate" hreflang="pt-BR" href="{url(pg['slug'])}">
  <link rel="alternate" hreflang="x-default" href="{url(pg['slug'])}">
  <meta name="theme-color" content="#1C233E">
  <meta property="og:type" content="{tipo_og}">
  <meta property="og:site_name" content="{C.SITE_NOME}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:url" content="{url(pg['slug'])}">
  <meta property="og:title" content="{esc(og_t)}">
  <meta property="og:description" content="{esc(d)}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(og_t)} — {C.SITE_NOME}">{extra_art}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(og_t)}">
  <meta name="twitter:description" content="{esc(d)}">
  <meta name="twitter:image" content="{img}">
  <link rel="icon" href="favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="96x96" href="favicon-96x96.png">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="manifest" href="manifest.webmanifest">
  <link rel="preload" href="fonts/montserrat-500-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/open-sans-400-latin.woff2" as="font" type="font/woff2" crossorigin>{pre}
  <link rel="stylesheet" href="css/site.css">
  <script type="application/ld+json">
{jsonld(pg)}
  </script>
</head>"""


def topo(pg):
    demo = "" if FINAL else ('<div class="demo" role="note">Versão de demonstração · fotos e dados entre '
                             'colchetes dourados serão trocados pelos do Dr. Paul</div>\n')
    itens = "".join(f'<a href="{href(s)}"{" aria-current=page" if pg["slug"] == s or pg.get("secao") == s else ""}>{n}</a>' for n, s in MENU)
    return f"""<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
{demo}<header class="topo">
  <div class="wrap">
    <a class="marca" href="./" aria-label="{C.SITE_NOME}, página inicial"><img src="img/logo-claro.png" width="832" height="211" alt="Paul Lynne Oliveira, cardiologista"></a>
    <button class="menu-botao" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav id="menu" class="menu" aria-label="Principal">{itens}<a class="btn btn-ouro" href="agendar.html">Agendar consulta</a></nav>
  </div>
</header>
<main id="conteudo">"""


def rodape():
    ano = 2026
    serv = "".join(f'<li><a href="{href(s["slug"])}">{s["nome"]}</a></li>' for s in C.SERVICOS)
    cond = "".join(f'<li><a href="{href(c["slug"])}">{c["nome"]}</a></li>' for c in C.CONDICOES)
    return f"""</main>
<footer class="rodape">
  <div class="wrap">
    <div class="grade">
      <div>
        <img class="logo-rodape" src="img/logo-claro.png" width="832" height="211" alt="Paul Lynne Oliveira, cardiologista" loading="lazy">
        <p>{C.MEDICO['nome']}, cardiologista em São Paulo. {C.REGISTRO}.</p>
        <p class="urgencia"><strong>Emergência?</strong> Ligue 192 (SAMU) ou vá ao pronto-socorro. <a href="quando-procurar-pronto-socorro.html">Veja os sinais de alarme</a>.</p>
      </div>
      <div><h2>Atendimento</h2><ul>{serv}<li><a href="exames-cardiologicos.html">Exames</a></li></ul></div>
      <div><h2>Condições</h2><ul>{cond}</ul></div>
      <div><h2>Consultório</h2><ul>
        <li><a href="agendar.html">Agendar consulta</a></li>
        <li><a href="consultorio.html">Endereço e horários</a></li>
        <li><a href="perguntas-frequentes.html">Perguntas frequentes</a></li>
        <li><a href="blog.html">Blog</a></li>
        <li><a href="imprensa.html">Imprensa</a></li>
        <li><a href="palestras-e-publicacoes.html">Palestras e publicações</a></li>
        <li><a href="politica-de-privacidade.html">Privacidade (LGPD)</a></li>
      </ul></div>
    </div>
    <div class="legal">
      Responsável técnico: {C.MEDICO['nome']} · {C.REGISTRO} · {C.CONSULTORIO['razao']}.<br>
      Conteúdo informativo, revisado pelo médico; não substitui a consulta. Site em conformidade com a Resolução CFM nº 2.336/2023 (publicidade médica).<br>
      © {ano} {C.SITE_NOME}. Registro do médico verificável no <a href="https://portal.cfm.org.br/busca-medicos" rel="noopener">portal do CFM</a>.
    </div>
  </div>
</footer>
<script>
document.querySelector('.menu-botao').addEventListener('click',function(){{var m=document.getElementById('menu');var a=m.classList.toggle('aberto');this.setAttribute('aria-expanded',a)}});
</script>
</body>
</html>
"""


def migalhas_html(pg):
    if pg["slug"] == "index":
        return ""
    itens = []
    for i, (n, s) in enumerate(pg["migalhas"]):
        if i == len(pg["migalhas"]) - 1:
            itens.append(f'<li aria-current="page">{n}</li>')
        else:
            itens.append(f'<li><a href="{href(s)}">{n}</a></li>')
    return f'<nav class="migalhas" aria-label="Você está em"><ol>{"".join(itens)}</ol></nav>'


def faq_html(faq, titulo="Perguntas frequentes"):
    if not faq:
        return ""
    itens = "".join(f"<details><summary>{q}</summary><div><p>{r}</p></div></details>" for q, r in faq)
    return f'<section class="faq" aria-labelledby="faq-t" style="padding:1rem 0"><h2 id="faq-t">{titulo}</h2>{itens}</section>'


def refs_html(refs):
    if not refs:
        return ""
    li = "".join(f'<li>{r["texto"]} <a href="{r["url"]}" rel="noopener">{r["url"].replace("https://", "")}</a></li>' for r in refs)
    return f'<aside class="referencias" aria-labelledby="ref-t"><h2 id="ref-t" style="font-size:1.05rem">Referências</h2><ol>{li}</ol></aside>'


def assinatura(pg):
    return (f'<div class="assinatura"><img src="favicon-96x96.png" width="52" height="52" alt="" loading="lazy">'
            f'<div>Escrito e revisado por <b><a href="sobre-dr-paul-lynne-oliveira.html">{C.MEDICO["nome"]}</a></b>, cardiologista · {C.REGISTRO}<br>'
            f'Publicado em <time datetime="{pg.get("publicado", HOJE)}">{data_br(pg.get("publicado", HOJE))}</time> · '
            f'Revisado em <time datetime="{pg.get("revisado", HOJE)}">{data_br(pg.get("revisado", HOJE))}</time></div></div>')


def data_br(iso):
    a, m, d = iso.split("-")
    meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    return f"{int(d)} de {meses[int(m) - 1]} de {a}"


def cta_final():
    return ('<div class="cta-final"><div><h2>Quer conversar sobre o seu coração?</h2>'
            '<p>Agende presencial ou teleconsulta. Sintomas de emergência: ligue 192.</p></div>'
            '<a class="btn btn-ouro" href="agendar.html">Agendar consulta</a></div>')


def montar(pg):
    if pg.get("html_completo"):
        corpo = pg["html_completo"]
    else:
        resumo = ""
        if pg.get("resumo"):
            resumo = ('<aside class="resumo" aria-label="Em resumo"><strong class="rotulo">Em resumo</strong><ul>'
                      + "".join(f"<li>{x}</li>" for x in pg["resumo"]) + "</ul></aside>")
        ass = assinatura(pg) if pg.get("tipo") in ("artigo", "medico") else ""
        corpo = f"""
<div class="cabeca-pagina"><div class="wrap">{migalhas_html(pg)}
  <h1>{pg['h1']}</h1>
  <p>{pg['lead']}</p>
</div></div>
<div class="estreito conteudo">
{resumo}{ass}
{pg['corpo']}
{faq_html(pg.get('faq'))}
{'' if pg.get('sem_cta') else cta_final()}
{refs_html(pg.get('refs'))}
</div>"""
    return cabeca(pg) + "\n" + topo(pg) + corpo + rodape()


# ---------- arquivos auxiliares ----------
def og_imagem(pg):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (0x1C, 0x23, 0x3E))
    dr = ImageDraw.Draw(im)
    for i in range(H):  # leve degradê
        c = int(8 * i / H)
        dr.line([(0, i), (W, i)], fill=(0x1C + c, 0x23 + c, 0x3E + c * 2))
    logo = Image.open(RAIZ / "img" / "logo-claro.png")
    logo.thumbnail((430, 120))
    im.paste(logo, (70, 60), logo)
    dr.rectangle([70, 230, 190, 236], fill=(0xCF, 0x9F, 0x53))
    fonte = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", 58)
    fonte2 = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 30)
    titulo = limpar(pg.get("og_titulo", pg["h1"]))
    linhas, atual = [], ""
    for p in titulo.split():
        teste = (atual + " " + p).strip()
        if dr.textlength(teste, font=fonte) > 1040:
            linhas.append(atual)
            atual = p
        else:
            atual = teste
    linhas.append(atual)
    y = 262
    for ln in linhas[:4]:
        dr.text((70, y), ln, font=fonte, fill=(255, 255, 255))
        y += 72
    dr.text((70, H - 78), "Cardiologista em São Paulo · " + limpar(C.REGISTRO), font=fonte2, fill=(0xCF, 0x9F, 0x53))
    im.save(RAIZ / "img" / "og" / f"{pg['slug']}.jpg", quality=86, optimize=True, progressive=True)


def robots():
    bots = ["Googlebot", "Bingbot", "Applebot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User",
            "Claude-SearchBot", "Claude-User", "DuckDuckBot"]
    if not FINAL:
        return "# Versão de demonstração: nada indexado até os dados reais entrarem.\nUser-agent: *\nDisallow: /\n"
    linhas = ["User-agent: *", "Allow: /", "Disallow: /tools/", ""]
    linhas += [f"User-agent: {b}" for b in bots] + ["Allow: /", "Disallow: /tools/", "", f"Sitemap: {D}/sitemap.xml", ""]
    return "\n".join(linhas)


def sitemap(paginas):
    itens = "".join(f"<url><loc>{url(p['slug'])}</loc><lastmod>{p.get('revisado', HOJE)}</lastmod></url>\n"
                    for p in paginas if p["slug"] != "404")
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{itens}</urlset>\n'


def manifest():
    return json.dumps({"name": C.SITE_NOME, "short_name": "Dr. Paul", "start_url": "./", "display": "standalone",
                       "background_color": "#1C233E", "theme_color": "#1C233E", "lang": "pt-BR",
                       "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                                 {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=1)


def main():
    paginas = C.paginas()
    for pg in paginas:
        (RAIZ / f"{pg['slug']}.html").write_text(montar(pg), encoding="utf-8", newline="\n")
        og_imagem(pg)
    (RAIZ / "sitemap.xml").write_text(sitemap(paginas), encoding="utf-8", newline="\n")
    (RAIZ / "robots.txt").write_text(robots(), encoding="utf-8", newline="\n")
    (RAIZ / "llms.txt").write_text(C.llms_txt(url), encoding="utf-8", newline="\n")
    (RAIZ / "manifest.webmanifest").write_text(manifest(), encoding="utf-8", newline="\n")
    (RAIZ / ".nojekyll").write_text("", encoding="utf-8")
    print(f"{len(paginas)} páginas geradas ({'final' if FINAL else 'demonstração'})")


if __name__ == "__main__":
    main()
