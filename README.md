# Site do Dr. Paul Lynne Oliveira (cardiologista)

Site estático (HTML + CSS, sem plugins), pensado para GitHub Pages.

- Conteúdo: `tools/conteudo.py` — dados pendentes aparecem como `P("...")` (caixa dourada tracejada).
- Gerar: `python tools/gerar.py` (demonstração: faixa + noindex + robots bloqueando) ou `python tools/gerar.py --final`.
- Conferir: `python tools/verificar.py` (title ≤60, description 140–160, 1 H1, JSON-LD válido, alt, links/âncoras, termos proibidos, páginas órfãs).
- Capturas e medições: `python tools/fotografar.py` (precisa do servidor local na porta 8792).
- Apresentação e questionário para o médico: `apresentacao/` (HTML → PDF).

Antes de publicar: trocar todos os `P(...)` pelos dados reais, trocar molduras `foto(...)` por `<img>` (WebP, width/height, alt, LCP com fetchpriority), definir `DOMINIO`, gerar com `--final`, criar `CNAME`, verificar Search Console/Bing, ligar a agenda do app.
