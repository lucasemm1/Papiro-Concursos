#!/usr/bin/env python3
"""Papiro Concursos v2 — gera a home (index.html) e as páginas de produto.

Uso: python3 gerar.py
Dados: concursos.json (catálogo), data/produtos.py (páginas de produto), data/sumario.json (sumário das apostilas).
"""
import json, html, re, sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).parent
sys.path.insert(0, str(RAIZ / "data"))
from produtos import PRODUTOS  # noqa: E402
import markdown as _md  # noqa: E402
from artigos import ARTIGOS  # noqa: E402

dados = json.loads((RAIZ / "concursos.json").read_text(encoding="utf-8"))
site = dados["site"]
SUM = json.loads((RAIZ / "data/sumario.json").read_text(encoding="utf-8"))
PIXEL = (RAIZ / "data/pixel.html").read_text(encoding="utf-8")
abertos = [c for c in dados["concursos"] if c["status"] == "aberto"]
abertos.sort(key=lambda c: (not c.get("destaque"), c.get("ordem", 50)))
e = lambda t: html.escape(str(t), quote=True)
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
def br(d):
    a, m, di = map(int, d.split("-")); return f"{di:02d}/{MESES[m-1]}"

I = {  # ícones (traço 2px, 24x24)
    "escudo": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "busca": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "escudo": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "banco": '<path d="M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18M12 3l9 5H3z"/>',
 "mapa": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "escola": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "livro": '<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4z"/><path d="M20 4h-4a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h5z"/>',
 "alvo": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "camadas": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
 "raio": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "impressora": '<path d="M6 9V3h12v6M6 18H4v-7h16v7h-2"/><path d="M6 14h12v7H6z"/>',
 "cadeado": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "lista": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
 "calendario": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "pdf": '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 "lampada": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>',
}
def ic(n, extra=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"{extra}>{I[n]}</svg>'

FONTES = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

DOM = "https://papiroconcursos.com.br"
GSV = (RAIZ / "data" / "google_verificacao.txt").read_text(encoding="utf-8").strip() if (RAIZ / "data" / "google_verificacao.txt").exists() else ""
def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'
def head(titulo, desc, extra="", path="/", img="/img/receita-federal/capa.webp", tipo="website"):
    gsv = f'<meta name="google-site-verification" content="{e(GSV)}">' if GSV else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{DOM}{path}">{gsv}
<meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:type" content="{tipo}"><meta property="og:site_name" content="Papiro Concursos"><meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{DOM}{path}"><meta property="og:image" content="{DOM}{img}"><meta name="twitter:card" content="summary_large_image">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta name="theme-color" content="#06101D">
<link rel="icon" type="image/svg+xml" href="/logo.svg">{FONTES}<link rel="stylesheet" href="/assets/v2.css">
{PIXEL}{extra}
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script><script defer src="/assets/origem.js"></script>
</head>"""

def capa(c): return c.get("capa") or c.get("imagem", "")

def header():
    itens = "".join(f'<a href="{e(c["url"])}"><img src="{e(capa(c))}" alt="" loading="lazy"><div><b>{e(c["titulo"])}</b><small>{e(c.get("orgao",""))} · R$ {e(c["a_partir_de"])}</small></div></a>' for c in abertos)
    return f"""<div class="tb"><b>Editais abertos:</b> <a href="/bacen-tecnico/">Banco Central</a>, <a href="/receita-federal/">Receita Federal</a> e <a href="/seduc-am-professor/">Seduc AM</a></div>
<header class="hd"><div class="w">
<a class="lg" href="/" aria-label="Papiro Concursos"><i>P</i><span>PAPIRO<small>CONCURSOS</small></span></a>
<form class="hs" action="/" role="search">{ic('busca')}<input name="q" type="search" placeholder="Busque concurso, cargo ou matéria" aria-label="Buscar"></form>
<nav class="nv"><div class="dd"><button type="button">Apostilas</button><div class="ddm">{itens}<a href="/apostilas/"><div><b>Comparar todas</b><small>Preço, páginas, questões e data da prova</small></div></a></div></div>
<a href="/#objetivos">Por objetivo</a><a href="/#como">Como funciona</a><a href="/sobre/">Quem somos</a><a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">Atendimento</a></nav>
<a class="b b-y" href="/#vitrine">Ver apostilas</a></div></header>"""

def footer():
    ap = "".join(f'<a href="{e(c["url"])}">{e(c["titulo"])}</a>' for c in abertos)
    yt = f'<a href="{e(site["youtube"])}" target="_blank" rel="noopener">YouTube</a>' if site.get("youtube") else ""
    return f"""<footer class="fo"><div class="w"><div class="cols">
<div><a class="lg" href="/"><i>P</i><span>PAPIRO<small>CONCURSOS</small></span></a><p>Criada por professores. Apostilas em PDF montadas em cima do edital: teoria do zero, questões comentadas no estilo da banca e simulados.</p></div>
<div><h4>Apostilas</h4><a href="/apostilas/">Comparar todas</a>{ap}</div>
<div><h4>Papiro</h4><a href="/sobre/">Quem somos</a><a href="/artigos/">Artigos e notícias</a><a href="/#como">Como funciona</a><a href="/#garantia">Garantia de 7 dias</a><a href="/#duvidas">Dúvidas frequentes</a></div>
<div><h4>Fale com a gente</h4><a href="{e(site['instagram'])}" target="_blank" rel="noopener">Instagram @papiroconcursosofc</a><a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">Atendimento pela DM</a>{yt}<a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">Pedir apostila de um concurso</a></div>
</div><div class="lgl"><span>© {date.today().year} Papiro Concursos · Material de estudo independente, sem vínculo com bancas ou órgãos públicos.</span><span>Pagamentos processados com segurança pela Kiwify</span></div></div></footer>"""

def card(c):
    fx = []
    if c.get("vagas"): fx.append(f"<span><b>{c['vagas']:,}</b> vagas</span>".replace(",", "."))
    if c.get("questoes"): fx.append(f"<span><b>{c['questoes']}</b> questões</span>")
    if c.get("prova"): fx.append(f"<span>Prova <b>{br(c['prova'])}</b></span>")
    tag = c.get("tag"); cor = c.get("tag_cor", "")
    bd = f'<span class="bd {cor}">{e(tag)}</span>' if tag else ""
    busca = " ".join([c["titulo"], c["uf"], c.get("orgao", ""), c.get("banca", ""), c.get("busca", "")]).lower()
    return f"""<a class="pc" href="{e(c['url'])}" data-n="{e(busca)}" data-c="{e(' '.join(c.get('cats', [])))}">
<div class="im">{bd}<img src="{e(capa(c))}" alt="Capa da apostila {e(c['titulo'])}" loading="lazy"></div>
<div class="tx"><small>{e(c['uf'])}</small><h3>{e(c['titulo'])}</h3><p class="mt">{e(c.get('orgao',''))} · {e(c.get('banca',''))}</p>
<div class="fx">{''.join(fx)}</div><p class="cd" data-prova="{e(c.get('prova',''))}"></p>
<div class="ft"><div><span>a partir de</span><b>R$ {e(c['a_partir_de'])}</b></div><i>Ver →</i></div></div></a>"""

MESX = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
def ext(d):
    a, m, di = map(int, d.split("-")); return f"{di}{'º' if di == 1 else ''} de {MESX[m-1]} de {a}"
def ficha(p):
    """Dados objetivos da apostila, usados no resumo da página, na comparação, no llms.txt e nos dados estruturados."""
    c = next(x for x in dados["concursos"] if x["id"] == p["catalogo"])
    k = lambda *ls: next((v for v, l in p["kpis"] if any(t in l for t in ls)), "")
    pg, qt = k("páginas"), k("comentad")
    unid = "itens" if any("itens" in l for _, l in p["kpis"]) else "questões"
    ed = (c.get("edital") or "").split(" · ")[0]; cats = c.get("cats") or []
    if "disc" in cats: base, sit = "para servir em qualquer concurso", "Disciplina, serve para qualquer edital"
    elif "pre" in cats:
        ano = (re.search(r"\d{4}", ed) or [""])[0]
        base = p.get("resumo_base") or f"a partir do último edital ({ano})"; sit = "Pré-edital: o novo edital ainda não saiu"
    else: base, sit = f"a partir do {ed} ({c['banca']})", f"Edital publicado ({ed})"
    prova = ext(c["prova"]) if c.get("prova") else ""
    vag = f"{c['vagas']:,}".replace(",", ".") if c.get("vagas") else ""
    frase = (f"A apostila {p['titulo']} da Papiro Concursos é um material em PDF de {pg} páginas, com teoria explicada do zero, {qt} {unid} "
             f"{'comentados' if unid == 'itens' else 'comentadas'} e simulado, feito {base}. Custa R$ {p['preco']} em pagamento único, com acesso imediato e 7 dias de garantia."
             + (f" A prova está marcada para {prova}." if prova else ""))
    linhas = [("Para qual concurso", f"{c['titulo']} · {c.get('orgao','')}"), ("Situação", sit), ("Banca", p.get("resumo_banca") or c.get("banca", "")), ("Vagas", vag), ("Data da prova", prova),
              ("Formato", "PDF em A4, para ler no celular, no computador ou imprimir"), ("Tamanho", f"{pg} páginas"), ("Questões", f"{qt} {unid} com comentário"),
              ("Preço", f"R$ {p['preco']}, pagamento único (Pix, cartão ou boleto)"), ("Entrega", "Link do PDF liberado após a aprovação do pagamento"), ("Garantia", "7 dias, com reembolso pela Kiwify")]
    if p.get("aviso"): frase += " " + p["aviso"]
    return dict(c=c, pg=pg, qt=qt, unid=unid, sit=sit, prova=prova, frase=frase, linhas=[(a, b) for a, b in linhas if b])
def faq_de(p):
    f = ficha(p); t = p["titulo"]; xs = list(p["faq"])
    ex = [[f"Quanto custa a apostila {t}?", f"R$ {p['preco']}, em pagamento único, por Pix, cartão de crédito ou boleto. Não tem mensalidade."],
          ["A apostila é em PDF ou impressa?", "É em PDF, no formato A4. Dá para estudar no celular, no tablet ou no computador e também imprimir. Não enviamos livro impresso pelos Correios."],
          ["Quantas páginas e questões tem?", f"São {f['pg']} páginas e {f['qt']} {f['unid']} com comentário, além da teoria de cada matéria."],
          ["Serve para quem está começando do zero?", "Serve. A teoria é explicada do zero e depois vem o treino com questões comentadas. É um material escrito: se você só aprende com videoaula, use junto com as aulas gratuitas do nosso canal no YouTube."],
          ["Dá para ver a apostila antes de comprar?", "Dá. Esta página mostra o sumário completo, módulo por módulo, e fotos de páginas reais do material."]]
    if f["prova"]: ex.insert(0, [f"Quando é a prova de {f['c']['titulo']}?", f"Está marcada para {f['prova']}, com a banca {f['c']['banca']}. Datas podem mudar por retificação, então confirme também no site da banca."])
    tem = {q for q, _ in xs}
    return xs + [x for x in ex if x[0] not in tem]
def faq_do_artigo(corpo):
    """Lê a seção 'Perguntas frequentes' do artigo (**Pergunta?** resposta) para os dados estruturados."""
    if "Perguntas frequentes" not in corpo: return []
    s = corpo.split("Perguntas frequentes", 1)[1].split("\n## ")[0]
    limpa = lambda t: re.sub(r"\s+", " ", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t).replace("**", "")).strip()
    return [(limpa(q), limpa(a)) for q, a in re.findall(r"\*\*([^*\n]+\?)\*\*\s*(.+?)(?=\n\s*\n|\Z)", s, re.S) if limpa(a)]
def ld_faq(xs): return ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in xs]})
def ld_mig(xs): return ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":DOM + u} for i, (n, u) in enumerate(xs)]})
ult = lambda pid: max([a.get("atualizado", a["data"]) for a in ARTIGOS if pid is None or a["produto"] == pid] or [""])

def home():
    cards = "\n".join(card(c) for c in abertos)
    aba_pol = '<button data-f="policial">Policiais</button>' if any('policial' in (c.get('cats') or []) for c in dados['concursos']) else ''
    por_id = {c["id"]: c for c in abertos}
    stk = [por_id[i] for i in ("ibge-recenseador", "receita-federal", "bacen-tecnico") if i in por_id]  # o último fica no meio, por cima
    pilha = "".join(f'<a href="{e(c["url"])}"><img src="{e(capa(c))}" alt="Capa {e(c["titulo"])}"></a>' for c in stk)
    total_q = sum(c.get("questoes", 0) for c in abertos)
    paginas = []
    for p in PRODUTOS.values():
        paginas += [f"/img/{p['img']}/pagina-{n}.webp" for n in p["paginas"]]
    mq = "".join(f'<img src="{x}" alt="Página de apostila Papiro" loading="lazy">' for x in paginas) * 2

    # Destaques (carrossel): apostilas com foto, na mesma ordem da vitrine
    import re as _re
    def _slide(p, c):
        prova = c.get("prova")
        gancho = f"prova em {br(prova)}" if prova and c.get("status") == "aberto" else "comece antes do edital"
        k = " · ".join(t for _, t in p["chips"][:3:2]) or "Apostila"
        lead = _re.sub("<[^>]+>", "", p["lead"]).split(". ")[0].rstrip(".") + "."
        lis = "".join(f"<li>{e(x)}</li>" for x in p["recebe"][:4])
        return (f'<div class="bn"><div><span class="k">{e(k)}</span><h2>{e(c["titulo"])}: {e(gancho)}</h2><p>{e(lead)}</p><ul>{lis}</ul>'
                f'<div class="pr"><div><small>pagamento único</small><b>R$ {e(p["preco"])}</b></div><a class="b b-lg" style="background:#0A1729;color:#F1E6CC" href="{e(c["url"])}">Ver a apostila →</a></div></div>'
                f'<div class="art"><img class="ft" src="/img/{p["img"]}/foto.webp" alt="{e(c["titulo"])}" loading="lazy"><img class="cv" src="{e(capa(c))}" alt="Capa da apostila {e(c["titulo"])}" loading="lazy"></div></div>')
    cand = []
    for p in PRODUTOS.values():
        c = por_id.get(p["catalogo"])
        if c and (RAIZ / "img" / p["img"] / "foto.webp").exists():
            cand.append((not c.get("destaque"), c.get("ordem", 50), p, c))
    cand.sort(key=lambda x: (x[0], x[1]))
    sl = [_slide(p, c) for _, _, p, c in cand[:6]]
    dots = "".join(f'<button aria-label="Destaque {i+1}"{" class=on" if i == 0 else ""}></button>' for i in range(len(sl))) if len(sl) > 1 else ""
    setas = ('<button class="dqa dqp" aria-label="Anterior"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>'
             '<button class="dqa dqn" aria-label="Próximo"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>') if len(sl) > 1 else ""
    destaques = (f'<section class="sec t0"><div class="w"><div class="dq" id="dq"><div class="dqt">{"".join(sl)}</div>'
                 f'{setas}<div class="dqd">{dots}</div></div></div></section>') if sl else ""
    objetivos = [
        ("banco", "#F6C24C", "Carreira bancária", "Banco do Brasil e Banco do Nordeste, com Conhecimentos Bancários completo.", "banco"),
        ("mapa", "#2FD39A", "Concursos federais", "Banco Central, Receita Federal, INSS e IBGE, de nível médio e superior.", "federal"),
        ("escudo", "#7DA8FF", "Carreiras policiais", "PM e Polícia Civil: editais abertos e pré-editais, com TAF e legislação.", "policia"),
        ("escola", "#B9A7FF", "Prefeituras e Educação", "Professores e equipe multiprofissional de prefeituras.", "prefeitura"),
        ("livro", "#EF6A4C", "Disciplinas para todos", "Português do zero ao avançado, para qualquer concurso.", "portugues"),
    ]
    obj = "".join(f'<a class="ob" href="#vitrine" data-q="{q}" style="--c:{c}"><div class="ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p><em>Ver apostilas →</em></a>' for i, c, t, d, q in objetivos)
    dif = [("alvo", "Na ordem do edital", "Cada apostila segue o conteúdo programático item por item. Nada fica de fora, nada sobra."),
           ("lista", "Questões comentadas", f"Mais de {total_q // 100 * 100} questões no estilo da banca, com o porquê de cada resposta."),
           ("camadas", "Simulados no formato real", "Mesmo número de questões, mesmos pesos e as regras de eliminação explicadas."),
           ("lampada", "Teoria do zero", "Linguagem simples, exemplos resolvidos e quadros com as pegadinhas que mais derrubam."),
           ("raio", "Acesso na hora", "Pagou, recebeu. A página de acesso abre com o seu PDF logo após a aprovação."),
           ("impressora", "Pronta para imprimir", "Diagramação profissional em A4, para estudar no papel ou na tela.")]
    difh = "".join(f"<div>{ic(i)}<h3>{t}</h3><p>{d}</p></div>" for i, t, d in dif)
    faq = [("Como recebo a apostila?", "Logo após a aprovação do pagamento você é levado a uma página de acesso com o link do PDF. Salve a página nos favoritos para baixar de novo quando quiser."),
           ("Quais as formas de pagamento?", "Pix, cartão de crédito ou boleto, pela Kiwify, uma das maiores plataformas de produtos digitais do Brasil."),
           ("E se eu não gostar?", "Você tem 7 dias de garantia. Peça o reembolso pela própria Kiwify e recebe 100% do valor."),
           ("Quem está por trás da Papiro?", "Um casal de professores licenciados, um deles em sala de aula hoje. É um projeto independente, sem vínculo com bancas, órgãos públicos ou cursinhos."),
           ("O material tem vínculo com a banca ou o órgão?", "Não. É material de estudo independente, montado a partir do edital publicado."),
           ("Meu concurso não está aqui. E agora?", "Mande o nome dele na DM do Instagram. Os concursos mais pedidos ganham apostila primeiro.")]
    faqh = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    return head("Papiro Concursos — apostilas em PDF feitas em cima do edital",
                "Apostilas em PDF para concursos 2027: Receita Federal, Banco Central, INSS, Banco do Brasil, BNB, IBGE, PM e Polícia Civil. Teoria do zero, questões comentadas e simulados, a partir de R$ 29,90, com 7 dias de garantia.",
                ld({"@context":"https://schema.org","@type":"Organization","name":"Papiro Concursos","url":DOM + "/","logo":DOM + "/logo.svg","description":"Apostilas em PDF para concursos públicos brasileiros, montadas a partir do edital. Projeto independente criado por um casal de professores licenciados.","areaServed":"BR","hasMerchantReturnPolicy":{"@type":"MerchantReturnPolicy","@id":DOM + "/#politica-reembolso","merchantReturnLink":DOM + "/sobre/#garantia"},"sameAs":[site["instagram"], "https://www.youtube.com/channel/UCHhIok5_C18rkrN7s5-ZpCg"]}) + ld_faq(faq) + ld({"@context":"https://schema.org","@type":"WebSite","name":"Papiro Concursos","url":DOM + "/","potentialAction":{"@type":"SearchAction","target":DOM + "/?q={search_term_string}","query-input":"required name=search_term_string"}})) + f"""<body>
{header()}
<section class="hero"><div class="w"><div>
<span class="k">Apostilas em PDF · acesso imediato</span>
<h1>Estude pelo material que <span class="hl">segue o edital</span>, item por item</h1>
<p class="lead">Teoria explicada do zero, questões comentadas no estilo da banca e simulados no formato oficial. Escolha o seu concurso e comece hoje.</p>
<form class="bs" action="/" onsubmit="return papiroBusca(this.q.value)"><input name="q" id="q" type="search" placeholder="Qual é o seu concurso? Ex.: IBGE, banco, professor" autocomplete="off"><button class="b b-y" type="submit">Buscar apostila</button></form>
<div class="qk">Mais buscados: <a href="#vitrine" data-q="banco central">Banco Central</a><a href="#vitrine" data-q="receita">Receita Federal</a><a href="#vitrine" data-q="banco do brasil">Banco do Brasil</a><a href="#vitrine" data-q="inss">INSS</a><a href="#vitrine" data-q="ibge">IBGE Recenseador</a><a href="#vitrine" data-q="nordeste">Banco do Nordeste</a><a href="#vitrine" data-q="portugues">Português</a><a href="#vitrine" data-q="professor">Professor</a></div>
<div class="ck"><div>{ic('raio')}PDF liberado na hora</div><div>{ic('escudo')}7 dias de garantia</div><div>{ic('cadeado')}Pix, cartão ou boleto</div></div>
</div><div class="stk">{pilha}<div class="fl a"><b>{total_q}+</b>questões comentadas</div><div class="fl c"><b>Edital aberto</b>Banco Central, prova em 11/04</div></div></div></section>

<div class="bk"><div class="w"><p>Questões no estilo de</p><span>Cesgranrio</span><span>FGV</span><span>Cebraspe</span><span>Vunesp</span><span>Instituto Seleção</span></div></div>

<section class="sec" id="objetivos"><div class="w"><span class="k">Por objetivo</span><h2 class="h2">Qual é a sua meta?</h2><p class="lead">Escolha o caminho e veja as apostilas feitas para ele.</p>
<div class="obj">{obj}</div></div></section>

<section class="sec t0" id="vitrine"><div class="w"><div class="vt"><div><span class="k">Vitrine</span><h2 class="h2">Apostilas disponíveis</h2></div>
<div class="tabs" role="tablist"><button class="on" data-f="">Todas</button><button data-f="prova">Prova marcada</button><button data-f="pre">Pré-edital</button>{aba_pol}<button data-f="disc">Disciplinas</button></div></div>
<div class="pg" id="grid">{cards}</div>
<p class="emp" id="empty">Não achamos esse concurso. <a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener" class="hl">Peça a sua apostila no Instagram →</a></p></div></section>

{destaques}

<section class="sec"><div class="w"><span class="k">Por dentro</span><h2 class="h2">Diagramação de editora, explicação que dá para entender</h2><p class="lead">Páginas reais das nossas apostilas: tabelas para revisar rápido, quadros de atenção, exemplos resolvidos e questões com gabarito comentado.</p></div>
<div class="mq"><div class="tr">{mq}</div></div></section>

<section class="sec t0"><div class="w"><span class="k">Por que a Papiro</span><h2 class="h2">Feita para o seu edital, não para qualquer prova</h2><div class="df">{difh}</div>
<div class="qm">{ic('escola')}<div><h3>Criada por um casal de professores</h3><p>Somos dois professores licenciados, e um de nós está em sala de aula hoje. Um projeto pequeno e independente, em que você fala direto com quem cuida dele.</p></div><a class="b" href="/sobre/">Conheça a Papiro</a></div></div></section>

<section class="sec t0" id="como"><div class="w"><span class="k">Como funciona</span><h2 class="h2">Do clique ao estudo em minutos</h2>
<div class="ps"><div><b>01</b><h3>Escolha o concurso</h3><p>Cada apostila tem a sua página com o conteúdo completo, a estrutura da prova e páginas de amostra.</p></div>
<div><b>02</b><h3>Pague como preferir</h3><p>Pix, cartão ou boleto, no checkout seguro da Kiwify.</p></div>
<div><b>03</b><h3>Baixe e estude</h3><p>Pagamento aprovado, a página de acesso abre com o seu PDF, pronto para ler ou imprimir.</p></div></div></div></section>

<section class="sec t0" id="garantia"><div class="w"><div class="gt"><div class="sl"><div><b>7</b>DIAS</div></div>
<div><h3>Garantia incondicional de 7 dias</h3><p>Baixou, estudou e não gostou? Peça o reembolso pela Kiwify em até 7 dias e receba 100% do valor, sem perguntas.</p></div>
<div class="py"><span>PIX</span><span>CARTÃO</span><span>BOLETO</span></div></div></div></section>

<section class="sec" id="duvidas"><div class="w fq"><div><span class="k">Dúvidas</span><h2 class="h2">Perguntas frequentes</h2><p class="lead">Não achou a resposta? <a class="hl" href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">Fale com a gente no Instagram.</a></p></div><div>{faqh}</div></div></section>
{footer()}
<script src="/assets/v2.js" defer></script>
</body></html>"""

def artigos_de(pid):
    """Artigos de um concurso: primeiro os guias ("concurso-...", "o que cai", TAF, prova), depois os mais novos."""
    guia = lambda a: bool(re.match(r"concurso-|taf-|prova-|o-que-cai", a["slug"])) or "-como-e-a-prova" in a["slug"]
    xs = sorted([a for a in ARTIGOS if a["produto"] == pid], key=lambda a: a.get("atualizado", a["data"]), reverse=True)
    return sorted(xs, key=lambda a: not guia(a))
def leia_tambem(a, n=8):
    """2 guias do concurso + rodízio pelos demais, para todo artigo receber links internos."""
    xs = [x for x in artigos_de(a["produto"]) if x["slug"] != a["slug"]]
    topo, resto = xs[:2], xs[2:]
    k = sum(map(ord, a["slug"])) % len(resto) if resto else 0
    xs = topo + (resto[k:] + resto[:k])
    if len(xs) < n: xs += [x for x in ARTIGOS if x["produto"] != a["produto"]][:n - len(xs)]
    return xs[:n]
def produto(p):
    c = next(x for x in dados["concursos"] if x["id"] == p["catalogo"])
    ck = p["checkout"]
    chips = "".join(f'<span class="{k}">{e(t)}</span>' for k, t in p["chips"])
    kp = "".join(f"<div><b>{e(v)}</b><span>{e(l)}</span></div>" for v, l in p["kpis"])
    rec = "".join(f"<li>{e(x)}</li>" for x in p["recebe"])
    linhas = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in p["tabela"]["linhas"])
    ths = "".join(f"<th>{e(x)}</th>" for x in p["tabela"]["cab"])
    cores = ["#F6C24C", "#2FD39A", "#7DA8FF", "#EF6A4C", "#C58BFF", "#4FD1E0", "#F59BC0", "#B8E065", "#FFB36B"]
    mods = [m for m in SUM[p["sumario"]] if m["i"] and m["t"] not in p.get("ocultar", [])]
    acc = ""
    for n, m in enumerate(mods):
        itens = "".join(f"<li>{e(re.sub(r'^PARTE \d+ · ', '', x))}</li>" for x in m["i"])
        t = re.sub(r"^PARTE \d+ · ", "", m["t"])
        acc += f'<details{" open" if n == 0 else ""} style="--c:{cores[n % len(cores)]}"><summary><i>{n+1:02d}</i><b>{e(t)}</b><span>{len(m["i"])} tópicos</span></summary><ol>{itens}</ol></details>'
    pv = "".join(f'<img src="/img/{p["img"]}/pagina-{n}.webp" alt="Página de dentro da apostila {e(p['titulo'])}" loading="lazy">' for n in p["paginas"])
    bo = "".join(f"<div>{ic(i)}<b>{e(t)}</b><span>{e(d)}</span></div>" for i, t, d in p["bonus"])
    fx = ficha(p); perguntas = faq_de(p)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in perguntas)
    resumo = f'''<section class="rs" id="resumo"><h2>Resumo da apostila</h2><p>{e(fx["frase"])}</p><dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in fx["linhas"])}</dl></section>'''
    rel = "".join(card(x) for x in abertos if x["id"] != c["id"])[:100000]
    prova = c.get("prova", "")
    ats = artigos_de(c["id"])[:9]
    blog = ("""<section class="sec t0" id="artigos"><span class="k">Estude de graça</span><h2 class="h2">Artigos sobre este concurso</h2><div class="al">""" + "".join(f'<a class="ai" href="/artigos/{a["slug"]}/"><span class="k">{e(a["tag"])}</span><h3>{e(a["titulo"])}</h3><p>{e(a["desc"])}</p></a>' for a in ats) + "</div></section>") if ats else ""
    caixa = lambda cls: f"""<div class="bx {cls}"><div class="cv"><img src="/img/{p['img']}/capa.webp" alt="Capa da apostila {e(p['titulo'])}"></div>
<div class="pr"><b>R$ {e(p['preco'])}</b><span>pagamento único</span></div><p class="nt">PDF com acesso imediato · Pix, cartão ou boleto</p>
<a class="b b-y b-lg b-full" href="{ck}">Quero a apostila →</a><ul>{rec}</ul>
<div class="sf">{ic('escudo')}<span><b style="color:var(--tx)">Garantia de 7 dias.</b> Não gostou, recebe o valor de volta. Compra segura pela Kiwify.</span></div>
<div class="sf">{ic('escola')}<span><b style="color:var(--tx)">Criada por professores.</b> <a class="hl" href="/sobre/">Veja quem está por trás da Papiro.</a></span></div></div>"""
    url = DOM + f"/{p['pasta']}/"
    prod_ld = ld({"@context":"https://schema.org","@type":"Product","name":"Apostila " + p["titulo"],"description":fx["frase"],"sku":p["pasta"],"category":"Apostila para concurso público em PDF","url":url,
        "image":[DOM + f"/img/{p['img']}/capa.webp"] + [DOM + f"/img/{p['img']}/pagina-{n}.webp" for n in p["paginas"]],"brand":{"@type":"Brand","name":"Papiro Concursos"},
        "additionalProperty":[{"@type":"PropertyValue","name":a,"value":b} for a, b in fx["linhas"] if a not in ("Preço", "Garantia")],
        "offers":{"@type":"Offer","price":p["preco"].replace(",", "."),"priceCurrency":"BRL","availability":"https://schema.org/InStock","itemCondition":"https://schema.org/NewCondition","url":url,"seller":{"@type":"Organization","name":"Papiro Concursos","url":DOM + "/"},
            "hasMerchantReturnPolicy":{"@id":DOM + "/#politica-reembolso"}}})
    faq_ld = ld_faq(perguntas)
    bc_ld = ld_mig([("Início", "/"), ("Apostilas", "/apostilas/"), ("Apostila " + p["titulo"], f"/{p['pasta']}/")])
    return head(p["seo_titulo"], p["seo_desc"], prod_ld + faq_ld + bc_ld, f"/{p['pasta']}/", f"/img/{p['img']}/capa.webp", "product") + f"""<body>
{header()}
<div class="w pl"><main>
<div class="crumb"><a href="/">Início</a><span>/</span><a href="/apostilas/">Apostilas</a><span>/</span>{e(p['titulo'])}</div>
<div style="padding:22px 0 40px"><div class="chp">{chips}</div>
<h1 style="font-size:clamp(40px,5.4vw,68px);margin:18px 0 18px">{p['h1']}</h1><p class="lead" style="font-size:18px">{p['lead']}</p>
<div class="kp">{kp}</div><p class="cdn" data-prova="{e(prova)}"></p></div>
{caixa('bx-m')}
{resumo}
<nav class="tn" id="tn"><a href="#prova" class="on">A prova</a><a href="#conteudo">{"Conteúdo" if p.get("aviso") else "Conteúdo completo"}</a><a href="#dentro">Por dentro</a><a href="#bonus">O que vem junto</a><a href="#faq">Dúvidas</a></nav>
<section class="sec" id="prova" style="padding-top:56px"><span class="k">{e(p['prova_k'])}</span><h2 class="h2">{e(p['prova_t'])}</h2><p class="lead">{p['prova_d']}</p>
<table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{linhas}</tbody></table><p class="nb">{p['tabela']['nota']}</p></section>
<section class="sec t0" id="conteudo"><span class="k">{"Conteúdo" if p.get("aviso") else "Conteúdo completo"}</span><h2 class="h2">Tudo o que está na apostila</h2><p class="lead">O sumário real, módulo por módulo. Abra cada um para ver os tópicos.</p><div class="ac">{acc}</div></section>
<section class="sec t0" id="dentro"><span class="k">Por dentro</span><h2 class="h2">Veja as páginas antes de comprar</h2><p class="lead">Quadros de atenção, tabelas, exemplos resolvidos e questões com gabarito comentado.</p><div class="pv2">{pv}</div></section>
<section class="sec t0" id="bonus"><span class="k">O que vem junto</span><h2 class="h2">Muito além da teoria</h2><div class="bo">{bo}</div></section>
<section class="sec t0 fq" id="faq" style="grid-template-columns:1fr;gap:10px"><div><span class="k">Dúvidas</span><h2 class="h2">Perguntas frequentes</h2></div><div>{faq}</div></section>
{blog}
</main><aside style="padding-top:62px;align-self:stretch">{caixa('')}</aside></div>
<section class="sec"><div class="w"><span class="k">Continue estudando</span><h2 class="h2">Outras apostilas</h2><div class="pg rel">{rel}</div></div></section>
{footer()}
<div class="mbar"><div><span>{e(p['titulo'])}</span><b>R$ {e(p['preco'])}</b></div><a class="b b-y" href="{ck}">Comprar</a></div>
<script src="/assets/v2.js" defer></script>
</body></html>"""

(RAIZ / "index.html").write_text(home(), encoding="utf-8")
for slug, p in PRODUTOS.items():
    (RAIZ / p["pasta"]).mkdir(exist_ok=True)
    (RAIZ / p["pasta"] / "index.html").write_text(produto(p), encoding="utf-8")
# casca nova (topo e rodapé) nas páginas antigas
for f in ["extremoz/index.html"]:
    s = (RAIZ / f).read_text(encoding="utf-8")
    s = re.sub(r'(<div class="tb">.*?</header>|<header>.*?</header>)', lambda m: "<!--HDR-->", s, count=1, flags=re.S)
    s = s.replace("<!--HDR-->", header())
    s = re.sub(r'<footer.*?</footer>', lambda m: footer(), s, count=1, flags=re.S)
    if "/assets/shell.css" not in s:
        s = s.replace("</head>", '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/shell.css"></head>', 1)
    (RAIZ / f).write_text(s, encoding="utf-8")

# ---------- artigos ----------
por_id_c = {c["id"]: c for c in dados["concursos"]}
def pagina_artigo(a):
    c = por_id_c.get(a["produto"], {})
    corpo = _md.markdown(re.sub(r"^(\(?[A-E]\) .*\S)$", r"\1  ", a["corpo"], flags=re.M), extensions=["tables"])  # alternativas de questão, uma por linha
    cta = f"""<div class="acta"><img src="{e(capa(c))}" alt=""><div><span class="k">Apostila Papiro</span><h3>{e(c.get('titulo',''))} · {e(c.get('orgao',''))}</h3><p>Teoria do zero, questões comentadas no estilo da banca e simulado completo. R$ {e(c.get('a_partir_de',''))}, acesso imediato e 7 dias de garantia.</p><a class="b b-y" href="{e(c.get('url','/'))}?utm_source=blog&utm_medium=artigo&utm_campaign={a['slug']}">Conhecer a apostila →</a></div></div>""" if c else ""
    rel = leia_tambem(a)
    chamada = f'<p class="atop">Está estudando para concurso? <a href="{e(c.get("url","/"))}?utm_source=blog&utm_medium=artigo-topo&utm_campaign={a["slug"]}">Veja a apostila {e(c["titulo"])} em PDF, por R$ {e(c["a_partir_de"])}</a></p>' if c else ""
    mod = a.get("atualizado", a["data"]); quando = ("atualizado em " if a.get("atualizado") else "") + br(mod)
    outros = "".join(f'<a href="/artigos/{x["slug"]}/">{e(x["titulo"])}</a>' for x in rel)
    art_ld = ld({"@context":"https://schema.org","@type":"Article","headline":a["titulo"],"description":a["desc"],"datePublished":a["data"],"dateModified":mod,"author":{"@type":"Organization","name":"Papiro Concursos"},"publisher":{"@type":"Organization","name":"Papiro Concursos","logo":{"@type":"ImageObject","url":DOM + "/logo.svg"}},"image":DOM + capa(c),"mainEntityOfPage":DOM + f"/artigos/{a['slug']}/"}) + ld_mig([("Início", "/"), ("Artigos", "/artigos/"), (a["titulo"], f"/artigos/{a['slug']}/")]) + (ld_faq(faq_do_artigo(a["corpo"])) if faq_do_artigo(a["corpo"]) else "")
    return head(a["titulo"] + " | Papiro Concursos", a["desc"], art_ld, f"/artigos/{a['slug']}/", capa(c) or "/logo.svg", "article") + f"""<body>
{header()}
<div class="w ar"><div class="crumb"><a href="/">Início</a><span>/</span><a href="/artigos/">Artigos</a><span>/</span>{e(a['tag'])}</div>
<article><span class="k">{e(a['tag'])} · {quando}</span><h1>{e(a['titulo'])}</h1><p class="lead">{e(a['desc'])}</p>
{chamada}<div class="arb">{corpo}</div>{cta}</article>
<aside class="aro"><h4>Leia também</h4>{outros}</aside></div>
{footer()}
<script src="/assets/v2.js" defer></script></body></html>"""
def indice_artigos():
    it = lambda a: f'<a class="ai" href="/artigos/{a["slug"]}/"><span class="k">{e(a["tag"])}</span><h3>{e(a["titulo"])}</h3><p>{e(a["desc"])}</p></a>'
    grupos = []
    for a in ARTIGOS:
        if a["produto"] not in grupos: grupos.append(a["produto"])
    grupos.sort(key=lambda g: (por_id_c.get(g, {}).get("prova") or "9999", g))
    nome = lambda g: por_id_c.get(g, {}).get("titulo", g)
    idx = "".join(f'<a href="#{g}">{e(nome(g))}</a>' for g in grupos)
    novos = "".join(it(a) for a in sorted(ARTIGOS, key=lambda a: a.get("atualizado", a["data"]), reverse=True)[:9])
    blocos = "".join(f'<h2 class="gh" id="{g}">{e(nome(g))}</h2><p class="gl"><a href="{e(por_id_c.get(g, {}).get("url", "/"))}">Ver a apostila {e(nome(g))} →</a></p><div class="al">{"".join(it(a) for a in artigos_de(g))}</div>' for g in grupos)
    return head("Artigos de concursos: editais, o que cai e como estudar | Papiro", "Guias por concurso: edital, vagas, o que cai, datas e como estudar para Receita Federal, Banco Central, INSS, Banco do Brasil, BNB, IBGE, PM e Polícia Civil.", ld_mig([("Início", "/"), ("Artigos", "/artigos/")]), "/artigos/") + f"""<body>
{header()}
<div class="w cp"><div class="crumb"><a href="/">Início</a><span>/</span>Artigos</div><span class="k">Blog da Papiro</span><h1>Artigos e notícias de concursos</h1><div class="gi">{idx}</div><h2 class="gh">Mais recentes</h2><div class="al">{novos}</div><div class="gb">{blocos}</div></div>
{footer()}<script src="/assets/v2.js" defer></script></body></html>"""
def pagina_apostilas():
    ps = sorted(PRODUTOS.values(), key=lambda p: (ficha(p)["c"].get("prova") or "9999", p["titulo"]))
    tr = "".join(f'<tr><td><a href="/{p["pasta"]}/"><b>{e(p["titulo"])}</b></a></td><td class="nw">{e("/".join(reversed(f["c"]["prova"].split("-"))) if f["prova"] else ("Pré-edital" if "pre" in (f["c"].get("cats") or []) else "Qualquer concurso"))}</td><td>{e(f["c"]["banca"])}</td><td>{e(f["pg"])}</td><td>{e(f["qt"])}</td><td class="nw">R$ {e(p["preco"])}</td></tr>' for p in ps for f in [ficha(p)])
    det = "".join(f'<div class="cz"><h3><a href="/{p["pasta"]}/">Apostila {e(p["titulo"])}</a></h3><p>{e(ficha(p)["frase"])}</p></div>' for p in ps)
    precos = sorted(float(p["preco"].replace(",", ".")) for p in ps); rs = lambda v: f"R$ {v:.2f}".replace(".", ",")
    faq = [("Qual apostila escolher?", "A do seu concurso e do seu cargo. Se o edital já saiu, prefira a apostila feita em cima dele. Se ainda não saiu, a de pré-edital serve para adiantar as matérias que se repetem de um edital para o outro."),
           ("Quanto custam as apostilas?", f"De {rs(precos[0])} a {rs(precos[-1])}, em pagamento único, por Pix, cartão ou boleto."),
           ("O que é uma apostila de pré-edital?", "É a apostila feita com base no último edital do concurso, para quem quer começar antes. Quando o edital novo sair, compare o conteúdo programático, porque matérias podem entrar ou sair."),
           ("As apostilas são em PDF?", "São, em formato A4. O link é liberado após a aprovação do pagamento e você pode ler na tela ou imprimir."),
           ("Tem garantia?", "Tem. São 7 dias para pedir o reembolso pela Kiwify.")]
    lst = ld({"@context":"https://schema.org","@type":"ItemList","name":"Apostilas para concursos da Papiro Concursos","itemListElement":[{"@type":"ListItem","position":i+1,"url":DOM + f"/{p['pasta']}/","name":"Apostila " + p["titulo"]} for i, p in enumerate(ps)]})
    return head("Apostilas para concursos 2027 em PDF: preços e comparação | Papiro", f"Compare as {len(ps)} apostilas em PDF da Papiro: data da prova, banca, páginas, questões comentadas e preço. Receita Federal, Banco Central, INSS, bancos, IBGE, PM e Polícia Civil.", lst + ld_faq(faq) + ld_mig([("Início", "/"), ("Apostilas", "/apostilas/")]), "/apostilas/") + f"""<body>
{header()}
<div class="w cp"><div class="crumb"><a href="/">Início</a><span>/</span>Apostilas</div><h1>Apostilas para concursos em PDF: compare todas</h1>
<p class="lead">São {len(ps)} apostilas, de {rs(precos[0])} a {rs(precos[-1])}. A tabela está na ordem da prova mais próxima.</p>
<div class="tw"><table class="tbl"><thead><tr><th>Apostila</th><th>Prova</th><th>Banca</th><th>Páginas</th><th>Questões</th><th>Preço</th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="nb">Para os cargos da Educação de Extremoz/RN, veja a <a class="hl" href="/extremoz/">página do concurso</a>. Datas de prova podem mudar por retificação; confirme no site da banca.</p>
<h2 class="gh">O que tem em cada uma</h2><div class="czs">{det}</div>
<h2 class="gh">Perguntas frequentes</h2><div class="fq1">{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)}</div></div>
{footer()}<script src="/assets/v2.js" defer></script></body></html>"""
def pagina_sobre():
    faq = [("A Papiro Concursos é confiável?", "Você pode conferir antes de pagar: cada apostila tem na página o sumário completo, páginas reais, número de questões e o edital usado. O pagamento é feito pela Kiwify e há 7 dias para pedir o reembolso."),
           ("Quem está por trás da Papiro?", "Um casal de professores licenciados, um deles em sala de aula hoje. É um projeto pequeno e independente."),
           ("Como recebo a apostila depois de pagar?", "Com o pagamento aprovado, abre uma página de acesso com o link do PDF. Salve essa página para baixar de novo quando quiser."),
           ("E se eu não gostar?", "Peça o reembolso pela Kiwify em até 7 dias e receba 100% do valor."),
           ("Como falo com a Papiro?", "Pela mensagem direta do Instagram @papiroconcursosofc.")]
    prox = "".join(card(c) for c in [c for c in abertos if c.get("destaque") and c.get("prova", "") > date.today().isoformat()][:4])
    faqh = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    return head("Papiro Concursos: quem somos, como funciona e garantia", "Quem está por trás da Papiro Concursos: um casal de professores licenciados. Veja como as apostilas são feitas, como receber o PDF e como funciona a garantia de 7 dias.", ld({"@context":"https://schema.org","@type":"AboutPage","name":"Como fazemos as apostilas","url":DOM + "/sobre/","about":{"@type":"Organization","name":"Papiro Concursos","url":DOM + "/","description":"Apostilas em PDF para concursos públicos, de um projeto independente criado por um casal de professores licenciados."}}) + ld_mig([("Início", "/"), ("Quem somos", "/sobre/")]) + ld_faq(faq), "/sobre/") + f"""<body>
{header()}
<div class="w ar"><div class="crumb"><a href="/">Início</a><span>/</span>Sobre</div><article><span class="k">Sobre a Papiro</span><h1>Quem somos e como fazemos as apostilas</h1>
<p class="lead">A Papiro Concursos foi criada por um casal de professores. Publicamos apostilas em PDF e conteúdo gratuito para quem estuda para concurso público.</p><div class="arb">
<h2>Quem está por trás</h2><p>Somos dois professores licenciados, e um de nós está em sala de aula hoje. A Papiro é pequena e independente: não é um cursinho nem uma grande editora. Quando você manda mensagem, fala direto com quem cuida do projeto.</p>
<h2>Partimos do edital</h2><p>A lista de matérias de cada apostila vem do conteúdo programático do edital. Quando o edital ainda não saiu, usamos o último publicado e avisamos, na página do produto, que se trata de pré-edital.</p>
<h2>Questões no estilo da banca</h2><p>As questões de treino são escritas no formato que a banca costuma usar, como múltipla escolha ou Certo/Errado, e trazem comentário para você entender o porquê da resposta. No fim, há simulado para treinar tempo e estratégia.</p>
<h2>O que mostramos antes da compra</h2><p>Cada página de produto traz o sumário completo, imagens de páginas reais, o número de páginas e de questões, a estrutura da prova e o preço. Compare tudo na <a href="/apostilas/">tabela de apostilas</a>.</p>
<h2>Encontrou um erro?</h2><p>Mande a página e o trecho pela <a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">mensagem direta do Instagram</a>. Nenhum material está livre de falhas, e editais e leis mudam: em caso de dúvida, vale sempre o texto oficial.</p>
<h2 id="garantia">Garantia e pagamento</h2><p>O pagamento é processado pela Kiwify, por Pix, cartão ou boleto. Se não gostar, peça o reembolso pela Kiwify em até 7 dias e receba 100% do valor. Como a apostila é um PDF, não há nada para enviar de volta.</p>
<h2>Independência</h2><p>A Papiro não tem vínculo com bancas, órgãos públicos ou cursinhos e não promete aprovação. O conteúdo gratuito está nos <a href="/artigos/">artigos</a> e no <a href="https://www.youtube.com/channel/UCHhIok5_C18rkrN7s5-ZpCg" target="_blank" rel="noopener">canal do YouTube</a>.</p>
</div></article></div>
<section class="sec t0"><div class="w"><span class="k">Editais com prova marcada</span><h2 class="h2">Qual é o seu concurso?</h2><div class="pg">{prox}</div><p class="nb"><a class="hl" href="/apostilas/">Ver e comparar todas as apostilas →</a></p></div></section>
<section class="sec t0"><div class="w fq"><div><span class="k">Dúvidas</span><h2 class="h2">Antes de comprar</h2></div><div>{faqh}</div></div></section>
{footer()}<script src="/assets/v2.js" defer></script></body></html>"""
for d, f in (("apostilas", pagina_apostilas), ("sobre", pagina_sobre)):
    (RAIZ / d).mkdir(exist_ok=True); (RAIZ / d / "index.html").write_text(f(), encoding="utf-8")
(RAIZ / "artigos").mkdir(exist_ok=True)
(RAIZ / "artigos" / "index.html").write_text(indice_artigos(), encoding="utf-8")
for a in ARTIGOS:
    (RAIZ / "artigos" / a["slug"]).mkdir(exist_ok=True)
    (RAIZ / "artigos" / a["slug"] / "index.html").write_text(pagina_artigo(a), encoding="utf-8")
# ---------- sitemap e robots ----------
urls = [("/", "1.0", ult(None))] + [(f"/{p['pasta']}/", "0.9", ult(p["catalogo"])) for p in PRODUTOS.values()] + [("/apostilas/", "0.9", ult(None)), ("/sobre/", "0.5", ""), ("/extremoz/", "0.6", ""), ("/artigos/", "0.7", ult(None))] + [(f"/artigos/{a['slug']}/", "0.7", a.get("atualizado", a["data"])) for a in ARTIGOS]
(RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{DOM}{u}</loc>{f'<lastmod>{lm}</lastmod>' if lm else ''}<priority>{pr}</priority></url>" for u, pr, lm in urls) + "</urlset>\n", encoding="utf-8")
# buscadores e assistentes de IA liberados; /obrigado/ (acesso de quem comprou) fechado para todos
BOTS = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot", "Applebot-Extended", "DuckAssistBot", "meta-externalagent", "*"]
(RAIZ / "robots.txt").write_text("\n".join(f"User-agent: {b}" for b in BOTS) + f"\nAllow: /\nDisallow: /obrigado/\n\nSitemap: {DOM}/sitemap.xml\n", encoding="utf-8")
ln = ["# Papiro Concursos", "", "> Apostilas em PDF para concursos públicos brasileiros, montadas a partir do edital, com teoria do zero, questões comentadas e simulado. Pagamento único pela Kiwify (Pix, cartão ou boleto), acesso após a aprovação e 7 dias de garantia.", "", "Projeto independente criado por um casal de professores licenciados, um deles em sala de aula, sem vínculo com bancas ou órgãos. Datas de prova podem mudar por retificação.", "", "## Apostilas", ""]
for p in sorted(PRODUTOS.values(), key=lambda p: (ficha(p)["c"].get("prova") or "9999", p["titulo"])): ln.append(f"- [Apostila {p['titulo']}]({DOM}/{p['pasta']}/): {ficha(p)['frase']}")
ln += [f"- [Comparação de todas as apostilas]({DOM}/apostilas/): prova, banca, páginas, questões e preço", "", "## Sobre", "", f"- [Quem somos e como fazemos as apostilas]({DOM}/sobre/)", "", "## Guias gratuitos por concurso", ""]
for c in abertos:
    for a in artigos_de(c["id"])[:6]: ln.append(f"- [{a['titulo']}]({DOM}/artigos/{a['slug']}/): {a['desc']}")
(RAIZ / "llms.txt").write_text("\n".join(ln) + "\n", encoding="utf-8")
print(f"home + {len(PRODUTOS)} páginas de produto geradas ({len(abertos)} no catálogo).")
