/* Registra de onde a visita veio e repassa ao checkout da Kiwify (utm_*). Só dados de campanha, nada pessoal. */
(function () {
  var K = 'papiro_origem', DIAS = 30, host = location.hostname.replace(/^www\./, '');
  var q = new URLSearchParams(location.search), g = function (k) { return (q.get(k) || '').slice(0, 80); };
  var ler = function () { try { var o = JSON.parse(localStorage.getItem(K)); return o && Date.now() - o.t < DIAS * 864e5 ? o : null; } catch (e) { return null; } };
  var pagina = location.pathname.replace(/^\/|\/$/g, '') || 'home', interno = g('utm_source') === 'blog';
  var ref = ''; try { ref = document.referrer ? new URL(document.referrer).hostname.replace(/^(www|l|lm|m|out)\./, '') : ''; } catch (e) {}
  var externo = ref && ref !== host && !/kiwify|vercel/.test(ref), o = null;
  if (g('utm_source') && !interno) {
    o = { s: g('utm_source'), m: g('utm_medium'), c: g('utm_campaign') || pagina };
  } else if (externo) {
    var busca = /^(google\.|bing\.|duckduckgo\.|search\.yahoo\.|ecosia\.)/.test(ref), ia = /chatgpt|openai|perplexity|gemini|claude\.ai|copilot/.test(ref);
    o = { s: ref.replace(/\.(com|com\.br|org|net|ai)$/, ''), m: busca ? 'organico' : ia ? 'ia' : 'referencia', c: pagina };
  } else if (!ler()) {
    o = { s: 'direto', m: 'direto', c: pagina };
  }
  if (o) { o.t = Date.now(); try { localStorage.setItem(K, JSON.stringify(o)); } catch (e) {} }
  o = ler() || o || { s: 'direto', m: 'direto', c: pagina };
  var artigo = interno ? g('utm_campaign') : '';
  var aplicar = function (a) {
    try {
      var u = new URL(a.href); if (u.hostname !== 'pay.kiwify.com.br') return;
      u.searchParams.set('utm_source', o.s); u.searchParams.set('utm_medium', o.m || 'nao-informado');
      u.searchParams.set('utm_campaign', o.c); u.searchParams.set('utm_content', artigo || pagina);
      a.href = u.toString();
    } catch (e) {}
  };
  var todos = function () { document.querySelectorAll('a[href*="pay.kiwify.com.br"]').forEach(aplicar); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', todos); else todos();
  document.addEventListener('click', function (ev) { var a = ev.target.closest && ev.target.closest('a[href*="pay.kiwify.com.br"]'); if (a) aplicar(a); }, true);
})();
