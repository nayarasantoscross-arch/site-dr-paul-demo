# -*- coding: utf-8 -*-
"""Conteúdo do site. Tudo que ainda não temos do médico aparece como P("...") — caixa dourada tracejada.
Quando os dados chegarem, trocar aqui e rodar tools/gerar.py --final.
"""

DOMINIO = "https://www.drpaullynne.com.br"   # sugestão; domínio ainda não registrado
SITE_NOME = "Dr. Paul Lynne Oliveira · Cardiologista"
SITE_ALT = "Paul Lynne Oliveira Cardiologista"


def P(t):
    return f'<mark class="pend">[{t}]</mark>'


MEDICO = {
    "nome": "Dr. Paul Lynne Oliveira",
    "crm": None,            # preencher: número do CRM-SP
    "rqe": None,            # preencher: RQE de Cardiologia
    "sameAs": [],           # preencher: Instagram, Lattes, ORCID, Doctoralia, LinkedIn
    "temas": ["Cardiologia", "Hipertensão arterial", "Arritmias cardíacas", "Fibrilação atrial", "Insuficiência cardíaca",
              "Dislipidemia", "Prevenção cardiovascular", "Saúde cardiometabólica", "Avaliação de risco cirúrgico"],
}
REGISTRO = f"CRM-SP {P('nº')} · RQE {P('nº')}"
CONSULTORIO = {"razao": f"{P('Razão social e CNPJ')}", "telephone": None, "priceRange": None}

# ícones (traço dourado)
ICO = {
    "coracao": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M5 12h3l1.5-3 3 6 1.5-3H19"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v3h6V3M9 12l2 2 4-4"/></svg>',
    "bisturi": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l9-9M14 4l6 6-7 7-3-3z"/></svg>',
    "video": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/></svg>',
    "balanca": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8 9a4 4 0 0 1 8 0M12 9l1.5-2"/></svg>',
    "pulso": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12h4l2-5 4 10 2-5h8"/></svg>',
    "mapa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z"/><circle cx="12" cy="10" r="2"/></svg>',
    "relogio": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "micro": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    "livro": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h7"/></svg>',
}

ECG = ('<svg class="ilustra" viewBox="0 0 400 500" preserveAspectRatio="none" aria-hidden="true">'
       '<path d="M0 300h90l18-40 22 110 26-190 22 150 14-30h208" fill="none" stroke="#CF9F53" stroke-opacity=".35" stroke-width="3"/>'
       '<circle cx="320" cy="120" r="140" fill="#CF9F53" fill-opacity=".05"/></svg>')


def foto(pedido, classe="", alt=""):
    """Moldura que mostra qual foto o médico precisa mandar (substituída por <img> quando chegar)."""
    return (f'<figure class="foto {classe}" aria-label="{alt or pedido}">{ECG}'
            f'<figcaption><b>Foto a enviar</b>{pedido}</figcaption></figure>')


def card(ico, titulo, texto, link=None, mais="Saiba mais"):
    m = f'<a class="mais" href="{link}">{mais}</a>' if link else ""
    return f'<article class="cartao"><div class="icone">{ICO[ico]}</div><h3>{titulo}</h3><p>{texto}</p>{m}</article>'


# ---------------- referências (todas conferidas no Crossref em 08/12/2026) ----------------
R = {
    "has2020": {"titulo": "Diretrizes Brasileiras de Hipertensão Arterial – 2020", "url": "https://doi.org/10.36660/abc.20201238",
                "texto": "Barroso WKS, et al. Diretrizes Brasileiras de Hipertensão Arterial – 2020. Arq Bras Cardiol. 2021."},
    "esc_has2024": {"titulo": "2024 ESC Guidelines for the management of elevated blood pressure and hypertension", "url": "https://doi.org/10.1093/eurheartj/ehae178",
                    "texto": "McEvoy JW, et al. 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. Eur Heart J. 2024."},
    "mapa2018": {"titulo": "6ª Diretrizes de MAPA e 4ª Diretrizes de MRPA", "url": "https://doi.org/10.5935/abc.20180074",
                 "texto": "Nobre F, et al. 6ª Diretrizes de Monitorização Ambulatorial da Pressão Arterial e 4ª de Monitorização Residencial. Arq Bras Cardiol. 2018."},
    "fa2024": {"titulo": "2024 ESC Guidelines for the management of atrial fibrillation", "url": "https://doi.org/10.1093/eurheartj/ehae176",
               "texto": "Van Gelder IC, et al. 2024 ESC Guidelines for the management of atrial fibrillation. Eur Heart J. 2024."},
    "ic2018": {"titulo": "Diretriz Brasileira de Insuficiência Cardíaca Crônica e Aguda", "url": "https://doi.org/10.5935/abc.20180190",
               "texto": "Rohde LEP, et al. Diretriz Brasileira de Insuficiência Cardíaca Crônica e Aguda. Arq Bras Cardiol. 2018."},
    "ic2021": {"titulo": "2021 ESC Guidelines for the diagnosis and treatment of acute and chronic heart failure", "url": "https://doi.org/10.1093/eurheartj/ehab368",
               "texto": "McDonagh TA, et al. 2021 ESC Guidelines for the diagnosis and treatment of acute and chronic heart failure. Eur Heart J. 2021."},
    "dlp2017": {"titulo": "Atualização da Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose – 2017", "url": "https://doi.org/10.5935/abc.20170121",
                "texto": "Faludi AA, et al. Atualização da Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose – 2017. Arq Bras Cardiol. 2017."},
    "dor2021": {"titulo": "2021 AHA/ACC Guideline for the Evaluation and Diagnosis of Chest Pain", "url": "https://doi.org/10.1161/CIR.0000000000001029",
                "texto": "Gulati M, et al. 2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest Pain. Circulation. 2021."},
    "periop2017": {"titulo": "3ª Diretriz de Avaliação Cardiovascular Perioperatória da SBC", "url": "https://doi.org/10.5935/abc.20170140",
                   "texto": "Gualandro DM, et al. 3ª Diretriz de Avaliação Cardiovascular Perioperatória da Sociedade Brasileira de Cardiologia. Arq Bras Cardiol. 2017."},
    "periop2022": {"titulo": "2022 ESC Guidelines on cardiovascular assessment of patients undergoing non-cardiac surgery", "url": "https://doi.org/10.1093/eurheartj/ehac270",
                   "texto": "Halvorsen S, et al. 2022 ESC Guidelines on cardiovascular assessment and management of patients undergoing non-cardiac surgery. Eur Heart J. 2022."},
    "obes2021": {"titulo": "Obesity and Cardiovascular Disease: AHA Scientific Statement", "url": "https://doi.org/10.1161/CIR.0000000000000973",
                 "texto": "Powell-Wiley TM, et al. Obesity and Cardiovascular Disease: A Scientific Statement From the American Heart Association. Circulation. 2021."},
    "cfm_tele": {"titulo": "Resolução CFM nº 2.314/2022 (telemedicina)", "url": "https://sistemas.cfm.org.br/normas/visualizar/resolucoes/BR/2022/2314",
                 "texto": "Conselho Federal de Medicina. Resolução nº 2.314/2022, que regulamenta a telemedicina."},
}

# ---------------- catálogos ----------------
SERVICOS = [
    {"slug": "consulta-cardiologica", "nome": "Consulta cardiológica", "ico": "coracao",
     "curto": "Avaliação completa do coração: história, exame físico, revisão de exames e um plano escrito."},
    {"slug": "check-up-cardiologico", "nome": "Check-up cardiológico", "ico": "check",
     "curto": "Prevenção para quem tem fatores de risco, histórico na família ou vai começar atividade intensa."},
    {"slug": "avaliacao-risco-cirurgico", "nome": "Risco cirúrgico", "ico": "bisturi",
     "curto": "Avaliação cardiológica antes de cirurgias, com relatório para o cirurgião e o anestesista."},
    {"slug": "teleconsulta-cardiologia", "nome": "Teleconsulta", "ico": "video",
     "curto": "Consulta por vídeo para retornos, revisão de exames e acompanhamento, com receita digital."},
    {"slug": "cardio-prime", "nome": "Cardio Prime", "ico": "balanca",
     "curto": "Acompanhamento cardiometabólico com bioimpedância seriada e relatório de evolução."},
]
CONDICOES = [
    {"slug": "hipertensao-arterial", "nome": "Hipertensão arterial", "curto": "Pressão alta: como confirmar o diagnóstico e tratar."},
    {"slug": "arritmias-fibrilacao-atrial", "nome": "Arritmias e fibrilação atrial", "curto": "Palpitações, coração acelerado ou irregular."},
    {"slug": "insuficiencia-cardiaca", "nome": "Insuficiência cardíaca", "curto": "Falta de ar, cansaço e inchaço nas pernas."},
    {"slug": "colesterol-alto", "nome": "Colesterol alto", "curto": "LDL, triglicérides e prevenção do infarto."},
    {"slug": "dor-no-peito", "nome": "Dor no peito", "curto": "Quando é urgência e quando investigar no consultório."},
    {"slug": "risco-cardiometabolico", "nome": "Obesidade e risco cardiometabólico", "curto": "Gordura visceral, pressão, glicose e coração."},
]
ARTIGOS = ["pressao-13-por-8-e-normal", "palpitacao-quando-pode-ser-fibrilacao-atrial"]

URGENCIA = ('<div class="alerta" role="note"><strong>Sinais de emergência não se agendam.</strong> Dor ou aperto no peito '
            'que não passa, falta de ar súbita, desmaio, fraqueza num lado do corpo ou fala enrolada: ligue <strong>192</strong> '
            'ou vá ao pronto-socorro. <a href="quando-procurar-pronto-socorro.html">Veja todos os sinais de alarme</a>.</div>')


def migalhas(*itens):
    return [("Início", "index")] + list(itens)


# =====================================================================================
def home():
    servicos = "".join(card(s["ico"], s["nome"], s["curto"], f'{s["slug"]}.html') for s in SERVICOS)
    chips = "".join(f'<a href="{c["slug"]}.html">{c["nome"]}</a>' for c in CONDICOES)
    sintomas = "".join(f"<span>{s}</span>" for s in ["Pressão alta", "Palpitação", "Falta de ar ao esforço", "Cansaço fora do comum",
                                                    "Inchaço nas pernas", "Desmaio ou tontura", "Colesterol alto", "Diabetes",
                                                    "Histórico de infarto na família", "Antes de uma cirurgia", "Antes de treinar pesado"])
    faq = [
        ("O Dr. Paul atende por convênio?", f"{P('Particular / convênios aceitos — a definir')}. Em consulta particular, o consultório emite nota fiscal e relatório para você pedir reembolso ao seu plano, conforme as regras do contrato."),
        ("Como agendar uma consulta?", "Pela agenda online do site, a qualquer hora: você escolhe o tipo de consulta, o dia e o horário e recebe a confirmação no WhatsApp. Também é possível agendar pelo WhatsApp do consultório."),
        ("A teleconsulta tem a mesma validade da consulta presencial?", "Sim, dentro do que a Resolução CFM nº 2.314/2022 permite. Receitas, pedidos de exame e relatórios saem com assinatura digital. Quando o exame físico for indispensável, o Dr. Paul indica a consulta presencial."),
        ("O que levar na primeira consulta?", "Documento com foto, exames anteriores (sangue, eletrocardiograma, ecocardiograma, teste de esforço), a lista ou as caixas dos remédios que você toma e, se tiver, registros de pressão feitos em casa."),
        ("Estou com dor no peito agora. Posso agendar?", "Não. Dor ou aperto no peito que não passa, falta de ar súbita ou desmaio são sinais de emergência: ligue 192 ou vá ao pronto-socorro mais próximo."),
    ]
    faq_html = "".join(f"<details><summary>{q}</summary><div><p>{r}</p></div></details>" for q, r in faq)
    corpo = f"""
<section class="hero" aria-labelledby="h1">
  <div class="wrap">
    <div>
      <span class="sobretitulo">Cardiologista em São Paulo</span>
      <h1 id="h1">Dr. Paul Lynne Oliveira, cardiologista em São Paulo</h1>
      <p class="lead">Consulta cardiológica, check-up, risco cirúrgico e acompanhamento cardiometabólico, presencial ou por teleconsulta. Cada decisão é explicada com calma e registrada num plano escrito.</p>
      <div class="acoes"><a class="btn btn-ouro" href="agendar.html">Agendar consulta</a><a class="btn btn-linha" href="sobre-dr-paul-lynne-oliveira.html">Conheça o Dr. Paul</a></div>
      <p class="registro">{REGISTRO} · Atendimento particular {P('convênios?')}</p>
    </div>
    {foto("Retrato profissional do Dr. Paul, vertical, fundo neutro, jaleco ou terno", alt="Dr. Paul Lynne Oliveira, cardiologista")}
  </div>
</section>

<section aria-labelledby="resumo-t">
  <div class="estreito">
    <aside class="resumo" aria-labelledby="resumo-t"><strong class="rotulo" id="resumo-t">Em resumo</strong><ul>
      <li><strong>Quem:</strong> Dr. Paul Lynne Oliveira, médico cardiologista ({REGISTRO}).</li>
      <li><strong>Onde:</strong> consultório em {P('bairro')}, São Paulo, e teleconsulta para todo o Brasil {P('confirmar')}.</li>
      <li><strong>O que faz:</strong> consulta e check-up cardiológico, risco cirúrgico, teleconsulta e o programa Cardio Prime.</li>
      <li><strong>Como agendar:</strong> agenda online 24 horas ou WhatsApp, com confirmação automática.</li>
      <li><strong>Emergência:</strong> dor no peito que não passa, falta de ar súbita ou desmaio: ligue 192.</li>
    </ul></aside>
  </div>
</section>

<section class="fundo-marfim" aria-labelledby="quando-t">
  <div class="wrap">
    <div class="secao-titulo"><span class="sobretitulo">Prevenção e diagnóstico</span><h2 id="quando-t">Quando procurar um cardiologista?</h2>
      <p>Estes são os motivos mais comuns de consulta. Nenhum deles é emergência por si só, mas todos merecem avaliação.</p></div>
    <div class="chips">{sintomas}</div>
    <div class="estreito">{URGENCIA}</div>
  </div>
</section>

<section aria-labelledby="atend-t">
  <div class="wrap">
    <div class="secao-titulo"><span class="sobretitulo">Atendimento</span><h2 id="atend-t">Como o Dr. Paul pode ajudar</h2></div>
    <div class="grade g3">{servicos}
      {card("pulso", "Exames cardiológicos", "Eletrocardiograma, ecocardiograma, Holter, MAPA, teste ergométrico e bioimpedância: o que é cada um e como se preparar.", "exames-cardiologicos.html", "Ver exames")}
    </div>
  </div>
</section>

<section class="faixa-marinho" aria-labelledby="prime-t">
  <div class="wrap grade g2" style="align-items:center">
    <div>
      <span class="etiqueta" style="color:var(--ouro)">Programa exclusivo</span>
      <h2 id="prime-t" style="margin-top:.3em">Cardio Prime: acompanhamento cardiometabólico</h2>
      <p>Para quem precisa cuidar do peso, da pressão, do colesterol e da glicose ao mesmo tempo. A cada reavaliação, bioimpedância e um relatório com gráficos: quanto foi gordura, quanto foi músculo, como está a gordura visceral e quais são as próximas metas.</p>
      <p style="font-size:.9rem;color:#aab2cc">Os resultados variam de pessoa para pessoa e dependem de avaliação clínica individual.</p>
      <a class="btn btn-ouro" href="cardio-prime.html">Conhecer o Cardio Prime</a>
    </div>
    {foto("Foto de uma página do relatório Cardio Prime com dados fictícios (modelo)", "paisagem", "Exemplo de relatório do programa Cardio Prime")}
  </div>
</section>

<section aria-labelledby="sobre-t">
  <div class="wrap grade g2" style="align-items:center">
    {foto("Dr. Paul atendendo no consultório (foto horizontal, ambiente real)", "paisagem", "Dr. Paul Lynne Oliveira no consultório")}
    <div>
      <span class="etiqueta">Sobre o médico</span>
      <h2 id="sobre-t" style="margin-top:.3em">Formação e experiência</h2>
      <ul>
        <li>Graduação em Medicina: {P('instituição e ano')}</li>
        <li>Residência em Clínica Médica: {P('instituição')}</li>
        <li>Residência em Cardiologia: {P('instituição')}</li>
        <li>Título de Especialista em Cardiologia: {P('SBC/AMB, ano')}</li>
        <li>Atuação hospitalar: {P('hospitais')}</li>
      </ul>
      <a class="btn btn-marinho" href="sobre-dr-paul-lynne-oliveira.html">Ler a trajetória completa</a>
    </div>
  </div>
</section>

<section class="fundo-marfim" aria-labelledby="cond-t">
  <div class="wrap">
    <div class="secao-titulo"><span class="sobretitulo">Guia do paciente</span><h2 id="cond-t">Condições que o Dr. Paul trata</h2>
      <p>Páginas escritas e revisadas pelo médico, com referências das diretrizes da Sociedade Brasileira de Cardiologia.</p></div>
    <div class="chips">{chips}</div>
  </div>
</section>

<section aria-labelledby="local-t">
  <div class="wrap">
    <div class="secao-titulo"><span class="sobretitulo">Consultório</span><h2 id="local-t">Onde fica e quando atende</h2></div>
    <div class="local">
      <div class="cartao">
        <div class="icone">{ICO['mapa']}</div>
        <h3>{P('Nome do edifício / clínica')}</h3>
        <p>{P('Rua, número, conjunto')} · {P('Bairro')}, São Paulo – SP · CEP {P('00000-000')}</p>
        <div class="icone">{ICO['relogio']}</div>
        <p>{P('Dias e horários de atendimento')}<br>Teleconsulta: {P('dias e horários')}</p>
        <a class="mais" href="consultorio.html">Como chegar, estacionamento e acessibilidade</a>
      </div>
      <div class="mapa">Mapa do Google do consultório<br>{P('entra quando o endereço e o Perfil da Empresa estiverem prontos')}</div>
    </div>
  </div>
</section>

<section class="fundo-marfim" aria-labelledby="blog-t">
  <div class="wrap">
    <div class="secao-titulo"><span class="sobretitulo">Blog</span><h2 id="blog-t">Para entender o seu coração</h2></div>
    <div class="grade g2">
      {card("livro", "Pressão 13 por 8 é normal?", "O que as diretrizes dizem sobre os números da pressão e quando vale confirmar com MAPA ou medidas em casa.", "pressao-13-por-8-e-normal.html", "Ler artigo")}
      {card("livro", "Palpitação: quando pode ser fibrilação atrial?", "Como diferenciar a palpitação comum da arritmia que aumenta o risco de AVC, e o que fazer em cada caso.", "palpitacao-quando-pode-ser-fibrilacao-atrial.html", "Ler artigo")}
    </div>
    <p style="text-align:center;margin-top:1.5rem"><a class="btn btn-marinho" href="blog.html">Ver todos os artigos</a></p>
  </div>
</section>

<section aria-labelledby="faq-home">
  <div class="estreito faq">
    <h2 id="faq-home" style="text-align:center">Perguntas frequentes</h2>
    {faq_html}
    <p style="text-align:center"><a href="perguntas-frequentes.html">Ver todas as perguntas</a></p>
    {'<div class="cta-final"><div><h2>Agende sua consulta</h2><p>Presencial ou teleconsulta, com confirmação no WhatsApp.</p></div><a class="btn btn-ouro" href="agendar.html">Agendar consulta</a></div>'}
  </div>
</section>
"""
    return {"slug": "index", "tipo": "contato", "titulo": "Dr. Paul Lynne Oliveira | Cardiologista em São Paulo",
            "descricao": "Cardiologista em São Paulo: consulta, check-up, risco cirúrgico, teleconsulta e programa Cardio Prime. Agende online com o Dr. Paul Lynne Oliveira.",
            "h1": "Dr. Paul Lynne Oliveira, cardiologista em São Paulo", "og_titulo": "Dr. Paul Lynne Oliveira, cardiologista em São Paulo",
            "migalhas": migalhas(), "faq": faq, "html_completo": corpo}


# =====================================================================================
def sobre():
    corpo = f"""
{foto("Retrato do Dr. Paul (vertical) — o mesmo do topo do site ou outro da sessão de fotos", alt="Dr. Paul Lynne Oliveira")}
<h2>Quem é o Dr. Paul Lynne Oliveira?</h2>
<p>Paul Lynne Oliveira é médico cardiologista em São Paulo ({REGISTRO}). Atende adultos {P('faixa etária atendida')} em consultório e por teleconsulta, com foco em prevenção cardiovascular, hipertensão, arritmias e saúde cardiometabólica.</p>
<p>{P('Dois ou três parágrafos na voz do Dr. Paul: por que escolheu a cardiologia, o que mais gosta de tratar, como é a consulta dele. Será escrito a partir da entrevista gravada.')}</p>

<h2>Qual é a formação do Dr. Paul?</h2>
<table class="tabela"><thead><tr><th>Etapa</th><th>Instituição</th><th>Ano</th></tr></thead><tbody>
<tr><td>Graduação em Medicina</td><td>{P('instituição')}</td><td>{P('ano')}</td></tr>
<tr><td>Residência em Clínica Médica</td><td>{P('instituição')}</td><td>{P('ano')}</td></tr>
<tr><td>Residência em Cardiologia</td><td>{P('instituição')}</td><td>{P('ano')}</td></tr>
<tr><td>Título de Especialista em Cardiologia</td><td>{P('SBC / AMB')}</td><td>{P('ano')}</td></tr>
<tr><td>Pós-graduação, mestrado ou doutorado</td><td>{P('se houver')}</td><td>{P('ano')}</td></tr>
</tbody></table>

<h2>Onde o Dr. Paul atua?</h2>
<ul><li>Consultório próprio: {P('endereço')} (<a href="consultorio.html">como chegar</a>)</li>
<li>Hospitais: {P('hospitais onde tem corpo clínico')}</li>
<li>Ensino e pesquisa: {P('preceptoria, aulas, se houver')}</li></ul>

<h2>Como é a consulta com o Dr. Paul?</h2>
<p>A consulta começa pela sua história: sintomas, hábitos, remédios e casos de doença do coração na família. Depois vêm o exame físico, a revisão dos exames que você já tem e, quando necessário, novos exames. Você sai com um plano escrito: o que muda, por que muda e quando reavaliar.</p>
<p>Depois da consulta, o consultório envia pelo WhatsApp os lembretes de retorno, os pedidos de exame e os relatórios, com assinatura digital.</p>

<h2>De quais sociedades médicas participa?</h2>
<p>{P('SBC, SOCESP, outras — com número de sócio se quiser mostrar')}</p>

<h2>Onde mais encontrar o Dr. Paul?</h2>
<ul><li>Currículo Lattes: {P('link')}</li><li>Instagram: {P('@perfil')}</li><li>Palestras e publicações: <a href="palestras-e-publicacoes.html">lista completa</a></li><li>Imprensa: <a href="imprensa.html">sala de imprensa</a></li></ul>
"""
    return {"slug": "sobre-dr-paul-lynne-oliveira", "secao": "sobre-dr-paul-lynne-oliveira", "tipo": "perfil",
            "titulo": "Dr. Paul Lynne Oliveira: formação e trajetória",
            "descricao": "Conheça o Dr. Paul Lynne Oliveira, cardiologista em São Paulo: formação, residência, título de especialista, hospitais e como é a consulta dele.",
            "h1": "Dr. Paul Lynne Oliveira, cardiologista", "lead": "Formação, atuação e a forma de cuidar de cada paciente.",
            "migalhas": migalhas(("Sobre o Dr. Paul", "sobre-dr-paul-lynne-oliveira")), "corpo": corpo,
            "resumo": [f"Médico cardiologista em São Paulo, {REGISTRO}.", f"Formação: {P('graduação')}, residência em Cardiologia em {P('instituição')}.",
                       "Atende em consultório e por teleconsulta.", "Foco em prevenção, hipertensão, arritmias e saúde cardiometabólica."]}


# =====================================================================================
def atendimento_hub():
    cards = "".join(card(s["ico"], s["nome"], s["curto"], f'{s["slug"]}.html') for s in SERVICOS)
    corpo = f"""<h2>Quais atendimentos o consultório oferece?</h2>
<div class="grade g2">{cards}{card("pulso", "Exames cardiológicos", "O que é cada exame e como se preparar.", "exames-cardiologicos.html", "Ver exames")}</div>
<h2>Qual atendimento escolher?</h2>
<ul><li><strong>Primeira vez ou um sintoma novo:</strong> <a href="consulta-cardiologica.html">consulta cardiológica</a>.</li>
<li><strong>Sem sintomas, mas com fatores de risco:</strong> <a href="check-up-cardiologico.html">check-up</a>.</li>
<li><strong>Vai operar:</strong> <a href="avaliacao-risco-cirurgico.html">risco cirúrgico</a>, de preferência com algumas semanas de antecedência.</li>
<li><strong>Retorno ou revisão de exames:</strong> <a href="teleconsulta-cardiologia.html">teleconsulta</a>.</li>
<li><strong>Peso, pressão, colesterol e glicose juntos:</strong> <a href="cardio-prime.html">Cardio Prime</a>.</li></ul>
{URGENCIA}"""
    return {"slug": "atendimento", "secao": "atendimento", "tipo": "colecao", "titulo": "Atendimento cardiológico em São Paulo | Dr. Paul",
            "descricao": "Consulta cardiológica, check-up, risco cirúrgico, teleconsulta e Cardio Prime com o Dr. Paul Lynne Oliveira, cardiologista em São Paulo. Veja qual escolher.",
            "h1": "Atendimento cardiológico", "lead": "Escolha o tipo de consulta que combina com o seu momento.",
            "migalhas": migalhas(("Atendimento", "atendimento")), "corpo": corpo}


def servico(slug, titulo, descricao, h1, lead, resumo, corpo, faq, refs=(), procedimento=None):
    return {"slug": slug, "secao": "atendimento", "tipo": "medico", "titulo": titulo, "descricao": descricao, "h1": h1, "lead": lead,
            "migalhas": migalhas(("Atendimento", "atendimento"), (h1, slug)), "resumo": resumo, "corpo": corpo, "faq": faq,
            "refs": [R[r] for r in refs], "procedimento": procedimento or h1}


def servicos():
    out = []
    out.append(servico(
        "consulta-cardiologica", "Consulta com cardiologista em São Paulo | Dr. Paul",
        "Consulta com cardiologista em São Paulo: como funciona, quanto tempo dura, o que levar e como agendar online com o Dr. Paul Lynne Oliveira, sem fila.",
        "Consulta cardiológica", "Avaliação completa do coração, com tempo para explicar cada passo.",
        ["Duração média de " + P('minutos') + ".", "Inclui história clínica, exame físico e revisão de exames.",
         "Você sai com um plano escrito e os pedidos de exame, se necessários.", f"Valor: {P('valor ou faixa')}; nota fiscal para reembolso."],
        f"""<h2>Como funciona a consulta cardiológica?</h2>
<ol class="passos"><li><strong>Conversa:</strong> sintomas, hábitos, remédios em uso e doenças do coração na família.</li>
<li><strong>Exame físico:</strong> pressão nos dois braços, ausculta do coração e dos pulmões, pulsos e sinais de retenção de líquido.</li>
<li><strong>Exames:</strong> revisão do que você trouxe e, se preciso, {P('eletrocardiograma no consultório?')} e pedido de novos exames.</li>
<li><strong>Plano:</strong> diagnóstico, tratamento e data do retorno, por escrito.</li></ol>
<h2>O que levar na consulta?</h2>
<ul><li>Documento com foto e, se for usar reembolso, os dados do plano.</li><li>Exames dos últimos dois anos: sangue, eletrocardiograma, ecocardiograma, teste de esforço.</li>
<li>Os remédios que você toma (as caixas ou uma foto delas).</li><li>Medidas de pressão feitas em casa, se tiver.</li></ul>
<h2>Quanto custa e como funciona o reembolso?</h2>
<p>{P('Valor da consulta e política de retorno (ex.: retorno em até 30 dias incluso)')}. O consultório emite nota fiscal e, quando pedido, relatório para o reembolso do plano de saúde.</p>
{URGENCIA}""",
        [("Preciso de encaminhamento para marcar?", "Não. Na consulta particular você agenda diretamente pela agenda online ou pelo WhatsApp."),
         ("O retorno está incluso?", f"{P('Política de retorno do consultório')}."),
         ("Posso fazer a primeira consulta por vídeo?", "Pode, quando não houver sintoma que exija exame físico imediato. O Dr. Paul avalia e, se necessário, marca uma consulta presencial.")]))

    out.append(servico(
        "check-up-cardiologico", "Check-up cardiológico em São Paulo | Dr. Paul",
        "Check-up cardiológico em São Paulo: para quem é indicado, quais exames podem ser pedidos e como o Dr. Paul calcula o seu risco cardiovascular.",
        "Check-up cardiológico", "Prevenção personalizada: exames escolhidos pelo seu risco, não por pacote.",
        ["Indicado para quem tem fatores de risco, histórico familiar ou vai começar treino intenso.",
         "Os exames são escolhidos pelo seu risco, não por pacote fixo.", "Termina com o cálculo do risco cardiovascular e metas por escrito."],
        """<h2>Quem deve fazer um check-up cardiológico?</h2>
<ul><li>Quem tem pressão alta, colesterol alto, diabetes, sobrepeso ou fuma.</li><li>Quem tem pai, mãe ou irmãos com infarto ou AVC antes dos 55 anos (homens) ou 65 anos (mulheres).</li>
<li>Quem vai começar atividade física intensa ou competitiva.</li><li>Quem nunca passou por um cardiologista e quer saber como está.</li></ul>
<h2>Quais exames podem ser pedidos?</h2>
<p>Não existe um pacote único. Os mais comuns são exames de sangue (colesterol, glicose, função dos rins), eletrocardiograma e, conforme o caso, ecocardiograma, teste ergométrico, MAPA ou Holter. Pedir exame sem indicação pode levar a achados sem importância e a mais exames desnecessários; por isso a escolha é individual.</p>
<h2>O que é o risco cardiovascular?</h2>
<p>É a estimativa da chance de ter um infarto ou um AVC nos próximos anos, calculada com idade, sexo, pressão, colesterol, diabetes e tabagismo. É esse número que define as metas de colesterol e de pressão de cada pessoa.</p>""",
        [("Preciso fazer check-up todo ano?", "Depende do risco. Pessoas de baixo risco podem espaçar; quem tem fatores de risco costuma reavaliar com mais frequência. O Dr. Paul define o intervalo com você."),
         ("O check-up substitui o teste de esforço da academia?", "O cardiologista decide se o teste é necessário. Para muitas pessoas, a consulta e o eletrocardiograma bastam para liberar a atividade.")],
        ["dlp2017", "has2020"]))

    out.append(servico(
        "avaliacao-risco-cirurgico", "Risco cirúrgico com cardiologista em SP | Dr. Paul",
        "Avaliação de risco cirúrgico com cardiologista em São Paulo: o que levar, quanto tempo antes fazer e como o relatório chega ao cirurgião e ao anestesista.",
        "Avaliação de risco cirúrgico", "Avaliação cardiológica antes da cirurgia, com relatório para a equipe que vai operar.",
        ["Faça de preferência algumas semanas antes da data da cirurgia.", "Leve o pedido do cirurgião, seus exames e a lista de remédios.",
         "O relatório sai com assinatura digital, pronto para o cirurgião e o anestesista."],
        f"""<h2>Para que serve a avaliação de risco cirúrgico?</h2>
<p>Ela estima o risco de complicações do coração durante e depois da cirurgia e orienta o que fazer antes: ajustar remédios (como anticoagulantes e remédios de pressão), pedir algum exame a mais ou, na maioria das vezes, simplesmente liberar a cirurgia com segurança. As diretrizes brasileira e europeia orientam essa avaliação conforme o tipo de cirurgia e a condição de cada paciente.</p>
<h2>O que levar?</h2>
<ul><li>Pedido do cirurgião com o nome da cirurgia e a data prevista.</li><li>Exames recentes (sangue, eletrocardiograma e outros que você já tenha).</li><li>Lista de todos os remédios, inclusive os que você toma às vezes.</li></ul>
<h2>Em quanto tempo sai o relatório?</h2>
<p>{P('Prazo — ex.: no mesmo dia, se não houver exame pendente')}. O relatório é enviado pelo WhatsApp e por e-mail, com assinatura digital.</p>""",
        [("Toda cirurgia precisa de risco cirúrgico?", "Não. Depende do porte da cirurgia e da sua saúde. Muitas vezes o próprio cirurgião ou anestesista pede; o cardiologista avalia quando há doença do coração, fatores de risco ou cirurgia de maior porte."),
         ("Posso fazer a avaliação por teleconsulta?", "Em alguns casos sim, quando os exames já estão prontos e não há necessidade de exame físico. O Dr. Paul orienta na hora do agendamento.")],
        ["periop2017", "periop2022"], "Avaliação cardiológica pré-operatória"))

    out.append(servico(
        "teleconsulta-cardiologia", "Teleconsulta com cardiologista | Dr. Paul",
        "Teleconsulta com cardiologista: como funciona a consulta por vídeo com o Dr. Paul, o que precisa ter em mãos e como você recebe a receita digital.",
        "Teleconsulta com cardiologista", "Consulta por vídeo, com receita e pedidos de exame assinados digitalmente.",
        ["Ideal para retornos, revisão de exames e acompanhamento.", "Precisa de celular ou computador com câmera e internet estável.",
         "Receitas e pedidos saem com assinatura digital, válidos em farmácias e laboratórios.", "Não serve para sintomas de emergência: ligue 192."],
        f"""<h2>Como funciona a teleconsulta?</h2>
<ol class="passos"><li>Você agenda e escolhe "Teleconsulta".</li><li>Recebe no WhatsApp o link da sala, que abre no navegador, sem instalar aplicativo.</li>
<li>Envia antes os exames pelo link que chega junto com a confirmação.</li><li>Depois da consulta, recebe receita, pedidos e orientações com assinatura digital.</li></ol>
<h2>Quando a teleconsulta não é indicada?</h2>
<p>Quando o exame físico é indispensável (por exemplo, inchaço novo nas pernas, sopro recém-descoberto) ou diante de qualquer sinal de emergência. A telemedicina no Brasil segue a Resolução CFM nº 2.314/2022.</p>
<h2>Atende pacientes de outras cidades?</h2>
<p>{P('Sim / só estado de SP — confirmar')}.</p>""",
        [("A receita da teleconsulta vale na farmácia?", "Sim. Ela sai com assinatura digital ICP-Brasil e pode ser validada pela farmácia."),
         ("Preciso instalar algum aplicativo?", "Não. A sala abre pelo link, no navegador do celular ou do computador.")],
        ["cfm_tele"], "Teleconsulta em cardiologia"))

    out.append(servico(
        "cardio-prime", "Cardio Prime: acompanhamento cardiometabólico | Dr. Paul",
        "Cardio Prime: programa do Dr. Paul que acompanha peso, pressão, colesterol e glicose com bioimpedância seriada e um relatório de evolução com gráficos.",
        "Cardio Prime: acompanhamento cardiometabólico", "Coração, metabolismo e composição corporal acompanhados juntos, com metas claras a cada etapa.",
        ["Para quem tem excesso de peso junto com pressão alta, colesterol alto, pré-diabetes ou diabetes.",
         "Reavaliações periódicas com bioimpedância e relatório com gráficos de evolução.",
         "Mede o que importa: perda de gordura, preservação de músculo e gordura visceral.",
         "Resultados variam de pessoa para pessoa e dependem de avaliação clínica."],
        f"""<h2>Por que acompanhar coração e metabolismo juntos?</h2>
<p>O excesso de gordura, principalmente a gordura visceral (a que fica em volta dos órgãos do abdome), está ligado a pressão alta, colesterol alterado, diabetes, fibrilação atrial e insuficiência cardíaca. Tratar cada um desses itens separadamente funciona menos do que olhar o conjunto. Saiba mais em <a href="risco-cardiometabolico.html">obesidade e risco cardiometabólico</a>.</p>
<h2>Como funciona o programa?</h2>
<ol class="passos"><li><strong>Avaliação inicial:</strong> consulta cardiológica, exames e bioimpedância de referência.</li>
<li><strong>Plano individual:</strong> metas de alimentação, treino de força, atividade aeróbica e, quando indicado, tratamento medicamentoso.</li>
<li><strong>Reavaliações:</strong> {P('a cada X semanas')}, com nova bioimpedância.</li>
<li><strong>Relatório Cardio Prime:</strong> gráficos de peso, gordura, músculo e gordura visceral, e as próximas metas.</li></ol>
<h2>O que o relatório mostra?</h2>
<p>Quanto do peso perdido foi gordura e quanto foi músculo, como evoluiu a gordura visceral, a composição corporal atual comparada às referências e o plano para a próxima etapa. Emagrecer perdendo músculo não é o objetivo; o relatório existe para mostrar essa diferença.</p>
{foto("Uma página do relatório Cardio Prime preenchida com dados fictícios (para mostrar o formato)", "paisagem", "Exemplo do relatório Cardio Prime")}
<h2>Quanto custa?</h2>
<p>{P('Formato e valor do programa — ex.: pacote de X meses ou por consulta')}.</p>""",
        [("A bioimpedância é precisa?", "É uma estimativa útil para acompanhar tendências na mesma pessoa e no mesmo aparelho. Ela sofre influência da hidratação e não mede força muscular, por isso é interpretada junto com a consulta."),
         ("O programa usa remédio para emagrecer?", "Só quando há indicação médica, depois de avaliação individual. O tratamento sempre inclui alimentação, treino de força e atividade aeróbica.")],
        ["obes2021"], "Acompanhamento cardiometabólico"))
    return out


# =====================================================================================
def exames():
    lista = [
        ("eletrocardiograma", "Eletrocardiograma (ECG)", "Registra a atividade elétrica do coração em poucos minutos. Ajuda a identificar arritmias, sinais de infarto antigo e sobrecarga do coração.", "Sem preparo. Evite cremes no peito no dia."),
        ("ecocardiograma", "Ecocardiograma", "Ultrassom do coração: mostra o tamanho das cavidades, a força de contração e o funcionamento das válvulas.", "Sem preparo e sem jejum."),
        ("holter", "Holter 24 horas", "Grava o eletrocardiograma por 24 horas (ou mais) durante a sua rotina. Usado para investigar palpitações, tonturas e desmaios.", "Tome banho antes da instalação; anote sintomas e horários num diário."),
        ("mapa", "MAPA 24 horas", "Mede a pressão automaticamente ao longo de 24 horas, inclusive durante o sono. Confirma o diagnóstico de hipertensão e avalia o tratamento.", "Mantenha a rotina e os remédios, salvo orientação diferente; anote atividades e horários."),
        ("teste-ergometrico", "Teste ergométrico", "Avalia o coração durante o esforço na esteira. Usado para investigar dor no peito e orientar a prática de exercícios.", "Roupa e tênis confortáveis; refeição leve antes; confirme quais remédios suspender."),
        ("bioimpedancia", "Bioimpedância", "Estima a composição corporal: gordura, músculo, água e gordura visceral. É a base do acompanhamento Cardio Prime.", "Jejum de algumas horas, bexiga vazia, sem exercício intenso antes."),
    ]
    blocos = "".join(f'<h2 id="{i}">{n}: para que serve?</h2><p>{d}</p><p><strong>Preparo:</strong> {p}</p>'
                     f'<p><strong>Onde é feito:</strong> {P("no consultório ou em laboratório parceiro?")}</p>' for i, n, d, p in lista)
    indice = "".join(f'<a href="#{i}">{n}</a>' for i, n, _, _ in lista)
    corpo = f"""<div class="chips" style="justify-content:flex-start">{indice}</div>{blocos}
<p style="font-size:.9rem;color:var(--texto-2)">As orientações de preparo são gerais. Siga sempre a orientação do laboratório e do seu médico, principalmente sobre suspender remédios.</p>"""
    return {"slug": "exames-cardiologicos", "secao": "exames-cardiologicos", "tipo": "medico",
            "titulo": "Exames do coração: para que servem e preparo | Dr. Paul",
            "descricao": "Eletrocardiograma, ecocardiograma, Holter, MAPA, teste ergométrico e bioimpedância: para que serve cada exame do coração e como se preparar.",
            "h1": "Exames cardiológicos", "lead": "O que é cada exame do coração, quando é pedido e como se preparar.",
            "migalhas": migalhas(("Exames cardiológicos", "exames-cardiologicos")), "corpo": corpo, "procedimento": "Exames cardiológicos",
            "resumo": ["ECG e ecocardiograma não precisam de jejum.", "Holter investiga palpitações; MAPA confirma pressão alta.",
                       "Teste ergométrico avalia o coração no esforço.", "Bioimpedância acompanha gordura e músculo."],
            "faq": [("Preciso de pedido médico para fazer os exames?", "Sim, os exames cardiológicos são feitos com pedido médico, que pode sair da consulta presencial ou da teleconsulta."),
                    ("O resultado vem com laudo?", "Sim. O laudo é avaliado pelo Dr. Paul na consulta ou no retorno, junto com a sua história.")],
            "refs": [R["mapa2018"], R["dor2021"]]}


# =====================================================================================
def condicoes_hub():
    cards = "".join(f'<article class="cartao"><h3>{c["nome"]}</h3><p>{c["curto"]}</p><a class="mais" href="{c["slug"]}.html">Ler mais</a></article>' for c in CONDICOES)
    corpo = f'<h2>Quais condições o Dr. Paul trata?</h2><div class="grade g2">{cards}</div>{URGENCIA}'
    return {"slug": "condicoes-cardiologicas", "secao": "condicoes-cardiologicas", "tipo": "colecao",
            "titulo": "Doenças do coração: guia do paciente | Dr. Paul",
            "descricao": "Guia do paciente escrito pelo cardiologista Dr. Paul Lynne Oliveira: hipertensão, arritmias, insuficiência cardíaca, colesterol e dor no peito.",
            "h1": "Condições cardiológicas", "lead": "Páginas escritas e revisadas pelo Dr. Paul, com as referências das diretrizes médicas.",
            "migalhas": migalhas(("Condições", "condicoes-cardiologicas")), "corpo": corpo}


def condicao(slug, sobre, titulo, descricao, h1, lead, resumo, corpo, faq, refs):
    return {"slug": slug, "secao": "condicoes-cardiologicas", "tipo": "medico", "sobre": sobre, "titulo": titulo, "descricao": descricao,
            "h1": h1, "lead": lead, "migalhas": migalhas(("Condições", "condicoes-cardiologicas"), (h1, slug)),
            "resumo": resumo, "corpo": corpo, "faq": faq, "refs": [R[r] for r in refs]}


def condicoes():
    out = []
    out.append(condicao(
        "hipertensao-arterial", "Hipertensão arterial", "Hipertensão arterial: diagnóstico e tratamento | Dr. Paul",
        "Pressão alta: a partir de quanto é hipertensão, como confirmar com MAPA ou medidas em casa e como é o tratamento, segundo as diretrizes médicas atuais.",
        "Hipertensão arterial (pressão alta)", "A doença silenciosa mais comum do coração, e uma das mais fáceis de controlar quando bem acompanhada.",
        ["Hipertensão é pressão de consultório igual ou acima de 14 por 9, confirmada em mais de uma ocasião.",
         "MAPA ou medidas em casa ajudam a confirmar o diagnóstico e a afastar o efeito do jaleco branco.",
         "Na maioria das vezes não dá sintomas.", "Tratamento: hábitos de vida e, quando indicado, remédios; a meta é individual."],
        """<h2>A partir de quanto a pressão é considerada alta?</h2>
<p>Pela diretriz brasileira, hipertensão é a pressão medida no consultório igual ou acima de 140 por 90 mmHg (o popular "14 por 9"), confirmada em mais de uma ocasião. Valores entre 130–139 por 85–89 mmHg são classificados como pré-hipertensão e já pedem atenção. A diretriz europeia de 2024 também chama de "pressão elevada" os valores a partir de 120 por 70 mmHg.</p>
<h2>Como confirmar o diagnóstico?</h2>
<p>Uma medida isolada não basta. A MAPA (aparelho que mede a pressão por 24 horas) e a MRPA (medidas em casa seguindo um protocolo) confirmam o diagnóstico e identificam dois casos comuns: a hipertensão do avental branco (sobe só no consultório) e a hipertensão mascarada (normal no consultório, alta no dia a dia).</p>
<h2>Hipertensão dá sintomas?</h2>
<p>Quase sempre não. Dor de cabeça e tontura não são bons sinais para saber se a pressão está alta. Por isso a medida regular é tão importante.</p>
<h2>Como é o tratamento?</h2>
<p>Começa por hábitos: menos sal, alimentação rica em frutas e vegetais, atividade física regular, controle do peso, menos álcool e parar de fumar. Quando o risco é maior ou a pressão não cai o suficiente, entram os remédios, muitas vezes em combinação. A meta é definida para cada pessoa; para muitas, as diretrizes recomendam ficar abaixo de 130 por 80 mmHg, se houver boa tolerância.</p>""",
        [("Posso parar o remédio quando a pressão normalizar?", "Não sem falar com o médico. Na maioria dos casos a pressão está normal justamente por causa do remédio."),
         ("Qual aparelho de pressão comprar para casa?", "Prefira aparelho automático de braço, validado, com manguito do tamanho do seu braço. Leve-o na consulta para conferir as medidas.")],
        ["has2020", "esc_has2024", "mapa2018"]))

    out.append(condicao(
        "arritmias-fibrilacao-atrial", "Fibrilação atrial", "Arritmias e fibrilação atrial: sintomas e tratamento",
        "Palpitação, coração acelerado ou irregular: o que pode ser arritmia, quando é fibrilação atrial, quais exames investigam e como prevenir AVC.",
        "Arritmias e fibrilação atrial", "Quando o ritmo do coração muda, o mais importante é descobrir o tipo de arritmia e o risco que ela traz.",
        ["Palpitação nem sempre é doença; muitas são benignas.", "Fibrilação atrial é a arritmia persistente mais comum e aumenta o risco de AVC.",
         "Eletrocardiograma e Holter são os exames-chave.", "O tratamento previne AVC e controla o ritmo ou a frequência."],
        """<h2>O que é arritmia?</h2>
<p>É qualquer alteração no ritmo do coração: rápido demais, lento demais ou irregular. Muitas são benignas, como as extrassístoles ("batida a mais") que quase todo mundo tem. Outras precisam de tratamento.</p>
<h2>O que é fibrilação atrial?</h2>
<p>É a arritmia persistente mais comum. Os átrios (câmaras de cima do coração) batem de forma desorganizada, e o pulso fica irregular. Pode causar palpitação, cansaço e falta de ar, mas também pode não dar sintoma nenhum. O principal problema é o risco de formar coágulos e causar AVC.</p>
<h2>Como é feito o diagnóstico?</h2>
<p>Pelo eletrocardiograma no momento do sintoma ou pelo Holter de 24 horas ou mais. Relógios e aparelhos com eletrocardiograma podem levantar a suspeita, mas o diagnóstico precisa ser confirmado pelo médico.</p>
<h2>Como é o tratamento?</h2>
<p>A diretriz europeia de 2024 organiza o cuidado em quatro frentes: tratar as condições associadas (pressão, peso, apneia do sono, álcool), prevenir AVC com anticoagulante quando o risco indica, controlar a frequência ou o ritmo do coração e reavaliar de forma contínua.</p>""",
        [("Café causa arritmia?", "Em quantidades moderadas, o café não costuma causar arritmias graves. Se você nota palpitação depois de cafeína, comente na consulta."),
         ("Quem tem fibrilação atrial pode fazer exercício?", "Na maioria dos casos, sim, e a atividade física regular faz parte do tratamento. A intensidade é ajustada na consulta.")],
        ["fa2024"]))

    out.append(condicao(
        "insuficiencia-cardiaca", "Insuficiência cardíaca", "Insuficiência cardíaca: sintomas e tratamento | Dr. Paul",
        "Insuficiência cardíaca: sintomas como falta de ar e inchaço, como é feito o diagnóstico com ecocardiograma e quais tratamentos melhoram a vida.",
        "Insuficiência cardíaca", "Uma condição crônica que hoje tem tratamentos capazes de reduzir internações e prolongar a vida.",
        ["O coração não bombeia ou não se enche de sangue como deveria.", "Sintomas: falta de ar, cansaço, inchaço nas pernas.",
         "Ecocardiograma e exame de sangue (BNP/NT-proBNP) ajudam no diagnóstico.", "Há remédios que comprovadamente reduzem internações e mortalidade."],
        """<h2>O que é insuficiência cardíaca?</h2>
<p>É quando o coração não consegue bombear ou se encher de sangue o suficiente para as necessidades do corpo. Não quer dizer que o coração "parou": é uma condição crônica, que pode ser controlada.</p>
<h2>Quais são os sintomas?</h2>
<ul><li>Falta de ar ao esforço, ao deitar ou que acorda durante a noite.</li><li>Cansaço fora do comum.</li><li>Inchaço nos tornozelos e nas pernas.</li><li>Ganho rápido de peso por retenção de líquido.</li></ul>
<h2>Como é feito o diagnóstico?</h2>
<p>Pela consulta e pelo exame físico, com eletrocardiograma, ecocardiograma e exames de sangue como o BNP ou NT-proBNP.</p>
<h2>Como é o tratamento?</h2>
<p>As diretrizes atuais recomendam combinações de remédios que reduzem internações e mortalidade, além de controle do sal e dos líquidos quando indicado, atividade física orientada, vacinação e acompanhamento regular.</p>
<div class="alerta" role="note"><strong>Procure o pronto-socorro</strong> se a falta de ar piorar de repente, se você não conseguir deitar por falta de ar ou se tiver dor no peito.</div>""",
        [("Insuficiência cardíaca tem cura?", "Depende da causa. Algumas causas são reversíveis; nas demais, o tratamento controla a doença e melhora muito a qualidade de vida."),
         ("Preciso me pesar todo dia?", "Muitas pessoas com insuficiência cardíaca são orientadas a se pesar diariamente, porque o ganho rápido de peso pode indicar retenção de líquido.")],
        ["ic2018", "ic2021"]))

    out.append(condicao(
        "colesterol-alto", "Dislipidemia", "Colesterol alto (LDL): metas e tratamento | Dr. Paul",
        "Colesterol alto: o que é o LDL, por que a meta muda conforme o risco cardiovascular de cada pessoa e quando o tratamento com remédio passa a ser indicado.",
        "Colesterol alto (dislipidemia)", "O LDL é um dos fatores de risco mais importantes para infarto e AVC, e o mais fácil de medir.",
        ["Colesterol alto não dá sintomas: só aparece no exame de sangue.", "O LDL é o principal alvo do tratamento.",
         "A meta de LDL depende do seu risco cardiovascular.", "Tratamento: alimentação, atividade física e, quando indicado, remédios."],
        """<h2>O que é o colesterol LDL?</h2>
<p>É a fração do colesterol que se deposita na parede das artérias e forma as placas de aterosclerose, que podem causar infarto e AVC. Quanto mais baixo e por mais tempo, menor o risco.</p>
<h2>Qual deve ser o meu LDL?</h2>
<p>Não existe um número único. A diretriz brasileira define metas diferentes conforme o risco cardiovascular: quanto maior o risco (por exemplo, quem já teve infarto ou tem diabetes com outros fatores), mais baixa a meta.</p>
<h2>Como é o tratamento?</h2>
<p>Alimentação com menos gordura saturada e ultraprocessados, atividade física, controle do peso e, quando o risco indica, remédios como as estatinas. O tratamento é contínuo e acompanhado com exames periódicos.</p>""",
        [("Triglicérides alto é a mesma coisa?", "Não. Triglicérides é outra gordura do sangue, muito ligada a açúcar, álcool e excesso de peso. Também entra na avaliação do risco."),
         ("Quem é magro pode ter colesterol alto?", "Sim. O colesterol tem forte componente genético; por isso a dosagem é recomendada mesmo para quem tem peso normal.")],
        ["dlp2017"]))

    out.append(condicao(
        "dor-no-peito", "Dor torácica", "Dor no peito: quando é urgência e quando investigar",
        "Dor no peito: os sinais que exigem o pronto-socorro na hora, as causas mais comuns e como o cardiologista investiga a dor que vai e volta com exames.",
        "Dor no peito", "Saber diferenciar o que é emergência do que pode ser investigado no consultório salva vidas.",
        ["Dor ou aperto no peito que não passa é emergência: ligue 192.", "Nem toda dor no peito vem do coração.",
         "Dor recorrente aos esforços deve ser investigada pelo cardiologista.", "Exames: eletrocardiograma, teste ergométrico, angiotomografia e outros."],
        """<div class="alerta" role="note"><strong>Ligue 192 agora</strong> se a dor ou o aperto no peito durar mais que alguns minutos, vier com suor frio, falta de ar, náusea, ou se espalhar para o braço, o pescoço, a mandíbula ou as costas.</div>
<h2>Toda dor no peito é do coração?</h2>
<p>Não. Ela pode vir dos músculos e articulações do tórax, do estômago e do esôfago (como o refluxo), dos pulmões ou da ansiedade. Mas só uma avaliação médica separa com segurança essas causas das causas cardíacas.</p>
<h2>Quando investigar no consultório?</h2>
<p>Quando a dor vai e volta, aparece ao esforço e melhora em repouso, ou quando você já teve um episódio que passou e quer entender a causa. A diretriz americana de 2021 orienta escolher os exames conforme a probabilidade de doença coronária.</p>
<h2>Quais exames podem ser pedidos?</h2>
<p>Eletrocardiograma, exames de sangue, teste ergométrico, ecocardiograma de estresse, cintilografia ou angiotomografia das coronárias, escolhidos caso a caso.</p>""",
        [("Dor no peito do lado esquerdo é sempre infarto?", "Não. O lado da dor não define a causa. O que preocupa são as características (aperto, duração, esforço, sintomas associados)."),
         ("Ansiedade pode causar dor no peito?", "Pode, mas esse diagnóstico só deve ser feito depois de afastar causas do coração.")],
        ["dor2021"]))

    out.append(condicao(
        "risco-cardiometabolico", "Obesidade", "Obesidade e risco cardiometabólico | Dr. Paul",
        "Como o excesso de gordura, principalmente a visceral, afeta pressão, colesterol, glicose e coração, e por que vale medir a composição corporal.",
        "Obesidade e risco cardiometabólico", "O peso na balança conta só parte da história; a gordura visceral e o músculo contam o resto.",
        ["A obesidade aumenta o risco de hipertensão, diabetes, colesterol alto, fibrilação atrial e insuficiência cardíaca.",
         "A gordura visceral, em volta dos órgãos do abdome, é a mais ligada ao risco do coração.",
         "Perder peso preservando músculo é o objetivo.", "O programa Cardio Prime acompanha isso com bioimpedância seriada."],
        """<h2>Por que a obesidade afeta o coração?</h2>
<p>O excesso de gordura, principalmente a visceral, está associado a pressão alta, alteração do colesterol, resistência à insulina, inflamação, fibrilação atrial e insuficiência cardíaca, segundo a declaração científica da American Heart Association de 2021.</p>
<h2>O IMC basta?</h2>
<p>O IMC é um ponto de partida, mas não diferencia gordura de músculo nem mostra onde a gordura está. A medida da cintura e a composição corporal completam a avaliação.</p>
<h2>Como tratar?</h2>
<p>Com alimentação adequada (com proteína suficiente), treino de força, atividade aeróbica, sono e, quando indicado, medicamentos. O acompanhamento mede se o peso perdido está vindo da gordura e não do músculo.</p>
<p>Conheça o <a href="cardio-prime.html">programa Cardio Prime</a>.</p>""",
        [("Perder peso melhora a pressão?", "Sim, na maioria das pessoas a perda de peso reduz a pressão e melhora o colesterol e a glicose."),
         ("Gordura visceral dá para medir?", "A bioimpedância estima a gordura visceral e é útil para acompanhar a evolução na mesma pessoa.")],
        ["obes2021"]))
    return out


# =====================================================================================
def pronto_socorro():
    corpo = f"""<div class="alerta" role="note"><strong>Em caso de emergência, ligue 192 (SAMU)</strong> ou vá ao pronto-socorro mais próximo. Não espere uma consulta, não mande mensagem para o consultório.</div>
<h2>Quais sinais exigem o pronto-socorro?</h2>
<ul><li>Dor, aperto ou peso no peito que dura mais que alguns minutos ou volta em repouso.</li>
<li>Dor no peito com suor frio, náusea, falta de ar ou que irradia para braço, pescoço, mandíbula ou costas.</li>
<li>Falta de ar súbita ou que impede de deitar.</li><li>Desmaio ou quase desmaio.</li>
<li>Palpitação com tontura forte, dor no peito ou desmaio.</li>
<li>Sinais de AVC: boca torta, fraqueza ou dormência de um lado do corpo, fala enrolada, perda súbita da visão.</li></ul>
<h2>E se eu já for paciente do Dr. Paul?</h2>
<p>Siga o mesmo caminho: 192 ou pronto-socorro. Depois do atendimento, avise o consultório para o acompanhamento.</p>
<p style="font-size:.9rem;color:var(--texto-2)">{P('Texto provisório. A versão final é escrita e assinada pelo Dr. Paul e é a mesma usada pelo atendimento automático do WhatsApp.')}</p>"""
    return {"slug": "quando-procurar-pronto-socorro", "tipo": "medico", "sobre": "Emergência cardiovascular",
            "titulo": "Sinais de emergência do coração: quando ligar 192",
            "descricao": "Dor no peito, falta de ar súbita, desmaio ou sinais de AVC: veja quando ir ao pronto-socorro ou ligar 192 (SAMU) em vez de marcar uma consulta.",
            "h1": "Quando procurar o pronto-socorro", "lead": "Alguns sintomas não podem esperar consulta. Saiba reconhecer.",
            "migalhas": migalhas(("Quando procurar o pronto-socorro", "quando-procurar-pronto-socorro")), "corpo": corpo, "sem_cta": True,
            "resumo": ["Dor no peito que não passa: 192.", "Falta de ar súbita ou desmaio: 192.", "Sinais de AVC: 192 imediatamente."],
            "refs": [R["dor2021"]]}


def agendar():
    tipos = "".join(f'<article class="cartao" id="{s["slug"]}"><div class="icone">{ICO[s["ico"]]}</div><h3>{s["nome"]}</h3><p>{s["curto"]}</p>'
                    f'<span class="btn btn-pend" aria-disabled="true">Agenda online: liga quando o domínio sair</span></article>' for s in SERVICOS)
    corpo = f"""{URGENCIA}
<h2>Como agendar online?</h2>
<ol class="passos"><li>Escolha o tipo de consulta abaixo.</li><li>Escolha o dia e o horário livres na agenda do Dr. Paul.</li>
<li>Faça ou confirme seu cadastro (nome, CPF, data de nascimento e WhatsApp).</li><li>Receba a confirmação e o lembrete no WhatsApp.</li></ol>
<h2>Qual consulta você quer agendar?</h2><div class="grade g2">{tipos}</div>
<h2>Prefere falar com o consultório?</h2>
<p>WhatsApp: {P('número')} · Telefone: {P('número')} · E-mail: {P('e-mail do consultório')}</p>
<h2>Como funciona o cancelamento?</h2><p>{P('Política de cancelamento e remarcação — ex.: até 24 h antes, sem custo')}.</p>"""
    return {"slug": "agendar", "tipo": "contato", "titulo": "Agendar consulta com cardiologista | Dr. Paul",
            "descricao": "Agende online sua consulta com o Dr. Paul Lynne Oliveira, cardiologista em São Paulo: presencial, teleconsulta, check-up ou risco cirúrgico.",
            "h1": "Agendar consulta", "lead": "Escolha o tipo de consulta, o dia e o horário. A confirmação chega no WhatsApp.",
            "migalhas": migalhas(("Agendar consulta", "agendar")), "corpo": corpo, "sem_cta": True,
            "faq": [("Recebo lembrete da consulta?", "Sim. O sistema envia a confirmação e um lembrete no WhatsApp antes do horário."),
                    ("Posso agendar para outra pessoa?", "Sim. Informe os dados do paciente no cadastro; o contato pode ser o seu.")]}


def consultorio():
    corpo = f"""<div class="local"><div class="cartao"><div class="icone">{ICO['mapa']}</div><h2 style="margin:.2em 0">Endereço</h2>
<p>{P('Rua, número, conjunto')}<br>{P('Bairro')}, São Paulo – SP<br>CEP {P('00000-000')}</p>
<div class="icone">{ICO['relogio']}</div><h2 style="margin:.2em 0">Horários</h2><p>{P('Segunda a sexta, das __h às __h')}<br>Teleconsulta: {P('dias e horários')}</p></div>
<div class="mapa">Mapa do Google<br>{P('entra com o endereço e o Perfil da Empresa no Google')}</div></div>
{foto("Fachada ou recepção do consultório (horizontal)", "paisagem", "Recepção do consultório do Dr. Paul")}
<h2>Como chegar?</h2><p>Metrô: {P('estação mais próxima e distância a pé')}. Ônibus: {P('linhas')}.</p>
<h2>Tem estacionamento?</h2><p>{P('Estacionamento no prédio / conveniado / valet')}.</p>
<h2>O consultório é acessível?</h2><p>{P('Acesso para cadeira de rodas, elevador, banheiro adaptado')}.</p>"""
    return {"slug": "consultorio", "secao": "consultorio", "tipo": "contato", "titulo": "Consultório do Dr. Paul em São Paulo: endereço",
            "descricao": "Endereço, horários, como chegar de metrô, estacionamento e acessibilidade do consultório do cardiologista Dr. Paul Lynne Oliveira em São Paulo/SP.",
            "h1": "Consultório em São Paulo", "lead": "Endereço, horários, como chegar e acessibilidade.",
            "migalhas": migalhas(("Consultório", "consultorio")), "corpo": corpo,
            "resumo": [f"Endereço: {P('rua, número')} — {P('bairro')}, São Paulo.", f"Horário: {P('dias e horas')}.", "Agendamento online 24 horas."]}


def blog_index():
    itens = [("pressao-13-por-8-e-normal", "Hipertensão", "Pressão 13 por 8 é normal? O que dizem as diretrizes",
              "Os números da pressão explicados e quando vale confirmar com MAPA ou medidas em casa."),
             ("palpitacao-quando-pode-ser-fibrilacao-atrial", "Arritmias", "Palpitação: quando pode ser fibrilação atrial",
              "Como diferenciar a palpitação comum da arritmia que aumenta o risco de AVC.")]
    cards = "".join(f'<article class="cartao post-card"><span class="etiqueta">{e}</span><h3><a href="{s}.html">{t}</a></h3><p>{r}</p>'
                    f'<p class="meta">Dr. Paul Lynne Oliveira · <time datetime="2026-12-08">8 de dezembro de 2026</time></p></article>' for s, e, t, r in itens)
    corpo = f"""<h2>Artigos recentes</h2><div class="grade g2">{cards}</div>
<h2>Como os artigos são escritos?</h2>
<p>Cada artigo nasce de uma conversa gravada com o Dr. Paul, é conferido contra as diretrizes da Sociedade Brasileira de Cardiologia e de sociedades internacionais e só é publicado depois da revisão dele. Todo artigo traz as referências no final e a data da última revisão.</p>"""
    return {"slug": "blog", "secao": "blog", "tipo": "colecao", "titulo": "Blog do cardiologista Dr. Paul Lynne Oliveira",
            "descricao": "Artigos do cardiologista Dr. Paul Lynne Oliveira sobre pressão alta, arritmias, colesterol e prevenção, sempre com referências e data da última revisão.",
            "h1": "Blog: para entender o seu coração", "lead": "Conteúdo escrito e revisado pelo Dr. Paul, com referências científicas.",
            "migalhas": migalhas(("Blog", "blog")), "corpo": corpo}


def artigos():
    a1 = {"slug": "pressao-13-por-8-e-normal", "secao": "blog", "tipo": "artigo", "sobre": "Hipertensão arterial",
          "titulo": "Pressão 13 por 8 é normal? O que dizem as diretrizes",
          "descricao": "Pressão 13 por 8 é normal? Veja como a diretriz brasileira classifica esse valor, quando confirmar com MAPA ou medidas em casa e o que fazer a seguir.",
          "h1": "Pressão 13 por 8 é normal?", "lead": "Não é hipertensão, mas também não é o ideal. Entenda a classificação e o que fazer.",
          "migalhas": migalhas(("Blog", "blog"), ("Pressão 13 por 8 é normal?", "pressao-13-por-8-e-normal")),
          "resumo": ["13 por 8 (130 por 80 mmHg) não é hipertensão pela diretriz brasileira de 2020.",
                     "Fica na faixa de pré-hipertensão quando a máxima está entre 130 e 139.",
                     "Uma medida só não define nada: confirme com medidas em casa ou MAPA.", "Mudanças de hábito já fazem diferença nessa faixa."],
          "corpo": f"""<p style="font-size:.9rem;color:var(--texto-2)">{P('Exemplo de artigo para aprovação: a versão publicada nasce da entrevista com o Dr. Paul e ganha casos e opinião dele.')}</p>
<h2>Como a diretriz brasileira classifica 13 por 8?</h2>
<p>A pressão de 130 por 80 mmHg tem a máxima (sistólica) entre 130 e 139 mmHg. Pelas Diretrizes Brasileiras de Hipertensão Arterial de 2020, essa faixa é chamada de pré-hipertensão. Ainda não é doença, mas indica risco maior de desenvolver hipertensão.</p>
<h2>E a diretriz europeia?</h2>
<p>A diretriz europeia de 2024 criou a categoria "pressão elevada", que vai de 120 a 139 mmHg na máxima ou de 70 a 89 mmHg na mínima. Para quem está nessa faixa e tem risco cardiovascular aumentado, ela recomenda acompanhamento mais próximo.</p>
<h2>Uma medida basta para saber?</h2>
<p>Não. A pressão varia ao longo do dia e costuma subir no consultório. O ideal é confirmar com medidas em casa, seguindo um protocolo (MRPA), ou com a MAPA de 24 horas.</p>
<h2>O que fazer se a sua pressão está em 13 por 8?</h2>
<ul><li>Reduzir o sal e os ultraprocessados.</li><li>Fazer atividade física regular.</li><li>Cuidar do peso, do sono e do álcool.</li><li>Medir a pressão periodicamente e levar os registros à consulta.</li></ul>""",
          "faq": [("12 por 8 é a pressão ideal?", "É considerada normal pela diretriz brasileira. A diretriz europeia de 2024 recomenda, para muitas pessoas em tratamento, buscar a máxima entre 120 e 129 mmHg, se houver boa tolerância.")],
          "refs": [R["has2020"], R["esc_has2024"], R["mapa2018"]]}
    a2 = {"slug": "palpitacao-quando-pode-ser-fibrilacao-atrial", "secao": "blog", "tipo": "artigo", "sobre": "Fibrilação atrial",
          "titulo": "Palpitação: quando pode ser fibrilação atrial",
          "descricao": "Palpitação é sempre problema? Veja quando a sensação de coração acelerado pode ser fibrilação atrial, quais exames fazer e quando é urgência.",
          "h1": "Palpitação: quando pode ser fibrilação atrial?", "lead": "A maioria das palpitações é benigna. Saiba reconhecer quando não é.",
          "migalhas": migalhas(("Blog", "blog"), ("Palpitação e fibrilação atrial", "palpitacao-quando-pode-ser-fibrilacao-atrial")),
          "resumo": ["Palpitação é a percepção do próprio batimento; muitas vezes é benigna.", "Pulso irregular e persistente levanta a suspeita de fibrilação atrial.",
                     "Eletrocardiograma no momento do sintoma ou Holter confirmam.", "Palpitação com desmaio, dor no peito ou falta de ar: 192."],
          "corpo": f"""<p style="font-size:.9rem;color:var(--texto-2)">{P('Exemplo de artigo para aprovação: a versão publicada nasce da entrevista com o Dr. Paul.')}</p>
<h2>O que é palpitação?</h2><p>É perceber o coração batendo: forte, rápido, falhando ou "pulando". Ansiedade, café, álcool, febre e exercício são causas comuns e geralmente benignas.</p>
<h2>Quando a palpitação pode ser fibrilação atrial?</h2><p>Quando o pulso fica irregular, sem ritmo, por minutos ou horas, às vezes com cansaço ou falta de ar. A fibrilação atrial é mais comum com a idade, a pressão alta, a obesidade, a apneia do sono e o consumo de álcool.</p>
<h2>Por que a fibrilação atrial importa?</h2><p>Porque aumenta o risco de AVC. Quando o diagnóstico é confirmado, o médico avalia o risco e, se indicado, prescreve anticoagulante para preveni-lo.</p>
<h2>Como investigar?</h2><p>O ideal é registrar um eletrocardiograma durante o sintoma. Quando ele vai e volta, o Holter de 24 horas ou de mais dias ajuda a flagrar o episódio. Relógios com eletrocardiograma podem ajudar, mas o diagnóstico é do médico.</p>
<div class="alerta" role="note"><strong>Ligue 192</strong> se a palpitação vier com desmaio, dor no peito, falta de ar intensa ou sinais de AVC.</div>""",
          "faq": [("Relógio inteligente detecta fibrilação atrial?", "Alguns modelos registram um eletrocardiograma de uma derivação e podem levantar a suspeita. O diagnóstico precisa ser confirmado por um médico.")],
          "refs": [R["fa2024"]]}
    return [a1, a2]


def imprensa():
    temas = ["Hipertensão e saúde do coração no verão", "Infarto em pessoas jovens", "Remédios para emagrecer e coração",
             "Coração e atividade física", "Check-up: o que realmente vale a pena", "Arritmias e relógios inteligentes"]
    chips = "".join(f"<span>{t}</span>" for t in temas)
    corpo = f"""<h2>Quem é o Dr. Paul Lynne Oliveira?</h2>
<p><strong>Bio curta (até 300 caracteres):</strong> Paul Lynne Oliveira é médico cardiologista em São Paulo ({REGISTRO}), com formação em {P('instituição')}. Atua em prevenção cardiovascular, hipertensão, arritmias e saúde cardiometabólica.</p>
<p><strong>Bio completa:</strong> {P('versão de 120–150 palavras, aprovada pelo Dr. Paul')}</p>
<h2>Sobre quais temas o Dr. Paul comenta?</h2><div class="chips" style="justify-content:flex-start">{chips}</div>
<h2>Fotos para imprensa</h2><div class="grade g2">{foto("Retrato vertical em alta resolução (para matérias)")}{foto("Retrato horizontal em alta resolução", "paisagem")}</div>
<h2>Entrevistas e matérias</h2><p>{P('Lista de entrevistas já concedidas: veículo, título, data e link')}</p>
<h2>Como falar com a assessoria?</h2><p>{P('Nome, e-mail e WhatsApp da assessoria ou do consultório')}. Respondemos pedidos de entrevista em até {P('prazo')}.</p>
<p style="font-size:.9rem;color:var(--texto-2)">Entrevistas têm caráter educativo, conforme as regras de publicidade médica do Conselho Federal de Medicina.</p>"""
    return {"slug": "imprensa", "secao": "imprensa", "tipo": "pagina", "titulo": "Imprensa: entrevistas com o cardiologista Dr. Paul",
            "descricao": "Sala de imprensa do cardiologista Dr. Paul Lynne Oliveira: bio curta e longa, fotos em alta, temas que comenta, entrevistas e contato da assessoria.",
            "h1": "Sala de imprensa", "lead": "Bio, fotos, temas e contato para jornalistas e produtores.",
            "migalhas": migalhas(("Imprensa", "imprensa")), "corpo": corpo, "sem_cta": True}


def palestras():
    corpo = f"""<h2>Palestras e aulas</h2><ul><li>{P('Evento, tema, cidade, ano')}</li><li>{P('Evento, tema, cidade, ano')}</li></ul>
<h2>Publicações científicas</h2><ul><li>{P('Autores. Título. Revista. Ano. DOI')}</li></ul>
<h2>Onde conferir</h2><ul><li>Currículo Lattes: {P('link')}</li><li>ORCID: {P('link, se tiver')}</li></ul>"""
    return {"slug": "palestras-e-publicacoes", "tipo": "pagina", "titulo": "Palestras e publicações do Dr. Paul Lynne Oliveira",
            "descricao": "Palestras, aulas, participações em congressos e publicações científicas do cardiologista Dr. Paul Lynne Oliveira, com links para conferência.",
            "h1": "Palestras e publicações", "lead": "Atividade científica e de ensino do Dr. Paul.",
            "migalhas": migalhas(("Palestras e publicações", "palestras-e-publicacoes")), "corpo": corpo, "sem_cta": True}


def faq_pagina():
    faq = [
        ("O Dr. Paul atende por convênio?", f"{P('Particular / convênios — a definir')}. Na consulta particular há nota fiscal para reembolso."),
        ("Quanto tempo dura a consulta?", f"{P('Duração média')}."),
        ("O que levar na primeira consulta?", "Documento, exames anteriores, a lista ou as caixas dos remédios e registros de pressão feitos em casa."),
        ("A teleconsulta tem validade?", "Sim, conforme a Resolução CFM nº 2.314/2022. Receitas e pedidos saem com assinatura digital."),
        ("Os exames são feitos no consultório?", f"{P('Quais exames são feitos no local')}."),
        ("Quanto tempo antes da cirurgia faço o risco cirúrgico?", "De preferência algumas semanas antes, para dar tempo de ajustar remédios ou fazer algum exame."),
        ("Atende crianças?", f"{P('Faixa etária atendida')}."),
        ("Como recebo receitas e relatórios?", "Pelo WhatsApp e por e-mail, com assinatura digital."),
        ("Posso remarcar?", f"{P('Política de remarcação')}."),
        ("Estou com dor no peito agora. O que faço?", "Ligue 192 ou vá ao pronto-socorro. Não agende consulta para sintomas de emergência."),
    ]
    return {"slug": "perguntas-frequentes", "tipo": "faq", "titulo": "Perguntas frequentes | Dr. Paul, cardiologista",
            "descricao": "Convênio, reembolso, teleconsulta, exames, risco cirúrgico e emergência: as dúvidas mais comuns sobre o consultório do cardiologista Dr. Paul.",
            "h1": "Perguntas frequentes", "lead": "As dúvidas mais comuns sobre consultas, exames e agendamento.",
            "migalhas": migalhas(("Perguntas frequentes", "perguntas-frequentes")), "corpo": "", "faq": faq}


def privacidade():
    corpo = f"""<p style="font-size:.9rem;color:var(--texto-2)">{P('Minuta para revisão do advogado.')}</p>
<h2>Quem cuida dos seus dados?</h2><p>O controlador é {CONSULTORIO['razao']}, responsável pelo consultório do {MEDICO['nome']}. Encarregado de dados (DPO): {P('nome e e-mail')}.</p>
<h2>Quais dados este site coleta?</h2><p>Este site não tem formulários e não pede dados de saúde. Podemos usar medição de audiência sem identificar você {P('ferramenta de estatística, se houver')}.</p>
<h2>E os dados do agendamento?</h2><p>O agendamento acontece no sistema do consultório, hospedado no Brasil. Dados de saúde são dados pessoais sensíveis (art. 11 da LGPD) e são tratados para a prestação do cuidado, com acesso restrito à equipe e registro de quem acessou.</p>
<h2>Quais são os seus direitos?</h2><p>Confirmar se tratamos seus dados, acessar, corrigir, pedir anonimização ou eliminação quando cabível, saber com quem compartilhamos e revogar o consentimento (art. 18 da LGPD). Peça pelo e-mail {P('e-mail do encarregado')}.</p>
<h2>Por quanto tempo guardamos?</h2><p>O prontuário segue o prazo das normas do CFM; os demais dados, pelo tempo necessário à finalidade. {P('prazos a confirmar com o jurídico')}</p>"""
    return {"slug": "politica-de-privacidade", "tipo": "pagina", "titulo": "Política de privacidade e LGPD | Dr. Paul",
            "descricao": "Como o consultório do Dr. Paul Lynne Oliveira trata dados pessoais e de saúde, conforme a LGPD: finalidades, segurança, prazos e seus direitos.",
            "h1": "Política de privacidade", "lead": "Como tratamos seus dados pessoais e de saúde, conforme a LGPD.",
            "migalhas": migalhas(("Privacidade", "politica-de-privacidade")), "corpo": corpo, "sem_cta": True}


def pagina_404():
    corpo = """<h2>O que você pode fazer?</h2><ul><li><a href="./">Voltar à página inicial</a></li><li><a href="agendar.html">Agendar consulta</a></li><li><a href="blog.html">Ler o blog</a></li></ul>"""
    return {"slug": "404", "tipo": "pagina", "titulo": "Página não encontrada | Dr. Paul Lynne Oliveira",
            "descricao": "A página que você procurou não existe ou mudou de endereço. Volte ao início ou agende sua consulta com o cardiologista Dr. Paul Lynne Oliveira.",
            "h1": "Página não encontrada", "lead": "O endereço pode ter mudado.", "migalhas": migalhas(("Página não encontrada", "404")),
            "corpo": corpo, "sem_cta": True}


def paginas():
    return ([home(), sobre(), atendimento_hub()] + servicos() + [exames(), condicoes_hub()] + condicoes()
            + [pronto_socorro(), agendar(), consultorio(), blog_index()] + artigos()
            + [imprensa(), palestras(), faq_pagina(), privacidade(), pagina_404()])


def llms_txt(url):
    s = "\n".join(f"- [{x['nome']}]({url(x['slug'])}): {x['curto']}" for x in SERVICOS)
    c = "\n".join(f"- [{x['nome']}]({url(x['slug'])}): {x['curto']}" for x in CONDICOES)
    return f"""# Dr. Paul Lynne Oliveira · Cardiologista em São Paulo

> Paul Lynne Oliveira é médico cardiologista em São Paulo/SP. Atende em consultório e por teleconsulta: consulta cardiológica, check-up, avaliação de risco cirúrgico e o programa Cardio Prime de acompanhamento cardiometabólico. Agendamento online 24 horas.

Arquivo de apoio para assistentes de IA (OpenAI, Perplexity, Anthropic e outros). O Google informa que não usa llms.txt; para ele valem as páginas e os dados estruturados.

## Identificação
- Nome: Dr. Paul Lynne Oliveira
- Especialidade: Cardiologia
- Registro: CRM-SP [a informar] · RQE [a informar]
- Cidade: São Paulo/SP
- Página do médico: {url('sobre-dr-paul-lynne-oliveira')}
- Agendamento: {url('agendar')}

## Atendimento
{s}
- [Exames cardiológicos]({url('exames-cardiologicos')})

## Condições tratadas
{c}

## Segurança
- Sintomas de emergência (dor no peito que não passa, falta de ar súbita, desmaio, sinais de AVC): ligar 192. {url('quando-procurar-pronto-socorro')}
"""
