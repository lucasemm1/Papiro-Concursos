"""Avisa o Bing e os buscadores do IndexNow (o Bing alimenta parte da busca de assistentes de IA) sobre páginas novas ou alteradas.
Rode depois do push, com o site já no ar:  python3 avisar_buscadores.py [url ...]
Sem argumentos, envia todo o sitemap."""
import json, pathlib, re, sys, urllib.request
RAIZ = pathlib.Path(__file__).parent
chave = next(p.stem for p in RAIZ.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
urls = sys.argv[1:] or re.findall(r"<loc>(.*?)</loc>", (RAIZ / "sitemap.xml").read_text(encoding="utf-8"))
corpo = json.dumps({"host": "papiroconcursos.com.br", "key": chave, "urlList": urls}).encode()
r = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", corpo, {"Content-Type": "application/json; charset=utf-8"}), timeout=30)
print(len(urls), "endereços enviados, resposta", r.status)
