#!/usr/bin/env python3
"""Gera a página inicial (index.html) a partir de concursos.json.

Uso: python3 gerar.py
Para adicionar um concurso: crie a pasta /<id>/index.html (copie /extremoz/ como modelo),
adicione o bloco em concursos.json e rode este script.
"""
import json, html
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).parent
dados = json.loads((RAIZ / "concursos.json").read_text(encoding="utf-8"))
site = dados["site"]
abertos = [c for c in dados["concursos"] if c["status"] == "aberto"]
abertos.sort(key=lambda c: (not c.get("destaque"), c.get("prova") or "9999"))

MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
e = lambda t: html.escape(str(t), quote=True)

def br(d):
    if not d:
        return ""
    a, m, di = map(int, d.split("-"))
    return f"{di:02d}/{MESES[m-1]}/{a}"

def card(c):
    fatos = []
    if c.get("vagas"): fatos.append(f"<div><b>{c['vagas']:,}</b>vagas</div>".replace(',', '.'))
    if c.get("cargos", 0) > 1: fatos.append(f"<div><b>{c['cargos']}</b>cargos</div>")
    if c.get("prova"): fatos.append(f"<div><b>{br(c['prova'])[:6]}</b>prova</div>")
    meta = " · ".join(x for x in [c.get("edital"), c.get("banca")] if x)
    insc = f'<p class="dl">Inscrições até <b>{br(c["inscricoes_ate"])}</b></p>' if c.get("inscricoes_ate") else ""
    img = f'<img src="{e(c["imagem"])}" alt="" loading="lazy">' if c.get("imagem") else ""
    preco = f'<div class="pr"><span>a partir de</span><b>R$ {e(c["a_partir_de"])}</b></div>' if c.get("a_partir_de") else ""
    return f"""<article class="cc" data-n="{e((c['titulo']+' '+c['uf']+' '+c.get('busca','')).lower())}">
  <a class="cc-top" href="{e(c['url'])}">{img}<div><div class="eb">{e(c['uf'])} · {e(c['orgao'])}</div><h3>{e(c['titulo'])}</h3><p class="meta">{e(meta)}</p></div></a>
  <div class="facts">{''.join(fatos)}</div>
  <p class="cd" data-prova="{e(c.get('prova',''))}"></p>{insc}
  <div class="cc-foot">{preco}<a class="btn buy" href="{e(c['url'])}">Ver apostilas <em>→</em></a></div>
</article>"""

dest = abertos[0] if abertos else None
cards = "\n".join(card(c) for c in abertos) or '<p class="sd">Novos concursos em breve.</p>'
yt = site.get("youtube")
yt_card = f'<a class="fr" href="{e(yt)}" target="_blank" rel="noopener"><b>▶</b><h3>Videoaulas no YouTube</h3><p>Aulas completas por disciplina, em sequência, de graça.</p></a>' if yt else ""

hero_dest = ""
if dest:
    hero_dest = f"""<a class="hd" href="{e(dest['url'])}"><span class="tag">{e(dest.get("tag","Inscrições abertas"))}</span>{'<img src="'+e(dest['imagem'])+'" alt="">' if dest.get('imagem') else ''}
<div class="eb">{e(dest['uf'])} · {e(dest.get('banca',''))}</div><h3>{e(dest['titulo'])}</h3>
<p class="cd big" data-prova="{e(dest.get('prova',''))}"></p><span class="btn buy">Ver apostilas <em>→</em></span></a>"""

PIXEL = """<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '1415542057289419');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id=1415542057289419&ev=PageView&noscript=1"
/></noscript>
<!-- End Meta Pixel Code -->"""

pagina = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Papiro Concursos — Apostilas focadas no edital para concursos abertos</title>
<meta name="description" content="Apostilas em PDF montadas a partir do edital de cada concurso: Base Comum + a específica do seu cargo, com questões comentadas e discursiva. Acesso imediato.">
<meta property="og:title" content="Papiro Concursos — Apostilas focadas no edital">
<meta property="og:description" content="Apostilas em PDF montadas a partir do edital: teoria explicada, questões comentadas e simulados.">
<meta property="og:image" content="https://papiroconcursos.com.br/img/extremoz/base_comum.jpg">
<link rel="icon" type="image/svg+xml" href="/logo.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,800&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/premium.css">
{PIXEL}
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script>
</head><body>
<div class="topbar"><b>Novo:</b> apostila pré-edital do Banco do Nordeste · <a href="/bnb/">conferir</a></div>
<header><div class="wrap"><a class="lg" href="/"><i>P</i>PAPIRO CONCURSOS</a>
<nav><a href="#concursos">Concursos</a><a href="#gratis">Grátis</a><a href="#duvidas">Dúvidas</a></nav></div></header>

<div class="hero"><div class="wrap hg"><div>
<div class="eb">Apostilas em PDF · acesso imediato</div>
<h1>A apostila do <em>seu</em> concurso, montada a partir do edital</h1>
<p>Escolha o seu concurso e estude pelo material feito <b>em cima do edital</b>: teoria explicada do zero, questões comentadas no estilo da banca e simulados.</p>
<div class="facts"><div><b>PDF</b>na hora</div><div><b>Pix</b>ou cartão</div><div><b>7 dias</b>de garantia</div></div>
<div class="cta" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn buy" href="#concursos">Ver concursos abertos <em>→</em></a><a class="btn ghost" href="#gratis">Estudar de graça</a></div>
</div>{hero_dest}</div></div>

<div class="trust"><div class="wrap">
<div><b>600+</b><span>questões comentadas</span></div>
<div><b>100%</b><span>na ordem do edital</span></div>
<div><b>7 dias</b><span>de garantia total</span></div>
<div><b>Na hora</b><span>PDF liberado após o Pix</span></div>
</div></div>

<section id="concursos"><div class="wrap"><div class="eb">Provas chegando</div><h2 class="st">Concursos com apostila</h2>
<div class="chips"><a href="#" data-q="">Todos</a><a href="#" data-q="ibge">IBGE</a><a href="#" data-q="banco">Bancários</a><a href="#" data-q="portugues">Português</a><a href="#" data-q="professor">Professor</a><a href="#" data-q="rn">Rio Grande do Norte</a></div>
<div class="filters"><input id="q" type="search" placeholder="Buscar por cidade ou cargo… ex: professor, Extremoz"></div>
<div class="grid" id="grid">
{cards}
</div><p class="empty" id="empty">Nenhum concurso encontrado. <a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">Peça o seu no Instagram →</a></p>
</div></section>

<section><div class="wrap"><div class="eb">Como funciona</div><h2 class="st">Três passos até a prova</h2>
<div class="how"><div><b>1</b><h3>Escolha o concurso</h3><p>Cada concurso tem a sua página, com vagas, datas e todas as apostilas por cargo.</p></div>
<div><b>2</b><h3>Monte sua apostila</h3><p>Leve a apostila do seu concurso. Quando há vários cargos, você paga só pelo seu.</p></div>
<div><b>3</b><h3>Estude na hora</h3><p>Pagamento aprovado, a página de acesso abre com os seus PDFs. Pix ou cartão, pela Kiwify.</p></div></div></div></section>

<section style="padding-top:0"><div class="wrap"><div class="why">
<div><div class="eb">Por que a Papiro</div><h2 class="st">Feita para o edital, não para qualquer prova</h2></div>
<ul><li><b>Na ordem do edital.</b> Os conteúdos seguem o anexo de cada cargo, sem enrolação.</li>
<li><b>Questões comentadas.</b> Cada apostila traz questões no estilo da banca, com explicação.</li>
<li><b>Discursiva.</b> Temas prováveis e guia de como montar a resposta.</li>
<li><b>Simulados.</b> Provas completas no formato oficial, com gabarito comentado.</li></ul></div></div></section>

<section style="padding-top:0"><div class="wrap"><div class="guar"><div class="seal"><div><b>7</b>DIAS</div></div>
<div><h3>Garantia incondicional de 7 dias</h3><p>Baixou, estudou e não gostou? Peça o reembolso pela Kiwify em até 7 dias e recebe 100% do valor, sem perguntas.</p></div>
<div class="pay"><span>PIX</span><span>CARTÃO</span><span>BOLETO</span></div></div></div></section>

<section id="gratis" style="padding-top:0"><div class="wrap"><div class="eb">De graça</div><h2 class="st">Comece a estudar agora</h2>
<div class="free">{yt_card}
<a class="fr" href="{e(site['instagram'])}" target="_blank" rel="noopener"><b>✦</b><h3>Dicas no Instagram</h3><p>Miniaulas em carrossel, novidades dos editais e avisos de novas apostilas.</p></a>
<a class="fr" href="{e(site['instagram_dm'])}" target="_blank" rel="noopener"><b>?</b><h3>Seu concurso não está aqui?</h3><p>Manda o nome dele na DM. Os mais pedidos ganham apostila primeiro.</p></a></div></div></section>

<section class="faq" id="duvidas" style="padding-top:0"><div class="wrap"><div class="eb">Dúvidas</div><h2 class="st">Perguntas frequentes</h2>
<details><summary>Como recebo a apostila?</summary><p>Logo após a aprovação do pagamento você é levado a uma página de acesso com os links dos PDFs. Salve a página ou baixe os arquivos.</p></details>
<details><summary>Qual a diferença entre Base Comum e Específica?</summary><p>A Base Comum cobre as matérias que caem para todos os cargos do concurso. A Específica cobre só a parte do seu cargo. Juntas, cobrem a prova inteira.</p></details>
<details><summary>O material tem vínculo com a banca ou o órgão?</summary><p>Não. É material de estudo independente, montado a partir do edital publicado.</p></details>
<details><summary>Posso pagar com Pix? Tem garantia?</summary><p>Sim, Pix ou cartão, pela Kiwify, com garantia de 7 dias.</p></details>
</div></section>

<footer><div class="wrap"><div class="fcols">
<div><a class="lg" href="/" style="margin:0"><i>P</i>PAPIRO CONCURSOS</a><p>Apostilas em PDF feitas em cima do edital, com teoria do zero, questões comentadas e simulados.</p></div>
<div><h4>Apostilas</h4>{''.join('<a href="'+e(c['url'])+'">'+e(c['titulo'])+'</a>' for c in abertos)}</div>
<div><h4>Papiro</h4>{('<a href="'+e(yt)+'" target="_blank" rel="noopener">YouTube</a>') if yt else ''}<a href="{e(site['instagram'])}" target="_blank" rel="noopener">Instagram @papiroconcursosofc</a><a href="{e(site['instagram_dm'])}" target="_blank" rel="noopener">Pedir um concurso</a><a href="#duvidas">Dúvidas</a></div>
</div><div class="fleg">© {date.today().year} Papiro Concursos · Material de estudo independente, sem vínculo com bancas ou órgãos públicos. Pagamentos processados pela Kiwify.</div></div></footer>
{'<div class="mbar"><div><span>'+e(dest['titulo'])+'</span><b>a partir de R$ '+e(dest['a_partir_de'])+'</b></div><a class="btn" href="'+e(dest['url'])+'">Ver apostilas</a></div>' if dest and dest.get('a_partir_de') else ''}
<script src="/assets/site.js" defer></script>
</body></html>
"""
(RAIZ / "index.html").write_text(pagina, encoding="utf-8")
print(f"index.html gerado com {len(abertos)} concurso(s) aberto(s).")
