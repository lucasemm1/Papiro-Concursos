(function () {
  var norm = function (t) { return (t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
  // contagem regressiva
  var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  document.querySelectorAll('[data-prova]').forEach(function (el) {
    var d = el.dataset.prova; if (!d) return;
    var p = d.split('-'), dias = Math.round((new Date(+p[0], +p[1] - 1, +p[2]) - hoje) / 864e5);
    el.textContent = dias > 1 ? 'Faltam ' + dias + ' dias para a prova' : dias === 1 ? 'A prova é amanhã' : dias === 0 ? 'A prova é hoje' : '';
  });
  // vitrine: busca + abas
  var grid = document.getElementById('grid'), q = document.getElementById('q'), vazio = document.getElementById('empty');
  var filtro = '';
  function aplicar() {
    if (!grid) return;
    var t = norm(q ? q.value : '').trim(), n = 0;
    grid.querySelectorAll('.pc').forEach(function (c) {
      var ok = (!filtro || (' ' + c.dataset.c + ' ').indexOf(' ' + filtro + ' ') > -1) &&
        (!t || t.split(/\s+/).every(function (w) { return norm(c.dataset.n).indexOf(w) > -1; }));
      c.style.display = ok ? '' : 'none'; if (ok) n++;
    });
    if (vazio) vazio.style.display = n ? 'none' : 'block';
  }
  window.papiroBusca = function (v) {
    if (!grid) return true;
    if (q) q.value = v; filtro = ''; marcarAba(''); aplicar();
    document.getElementById('vitrine').scrollIntoView({ behavior: 'smooth' }); return false;
  };
  function marcarAba(f) { document.querySelectorAll('.tabs button').forEach(function (b) { b.classList.toggle('on', b.dataset.f === f); }); }
  document.querySelectorAll('.tabs button').forEach(function (b) { b.onclick = function () { filtro = b.dataset.f; marcarAba(filtro); aplicar(); }; });
  if (q) q.addEventListener('input', aplicar);
  document.querySelectorAll('[data-q]').forEach(function (a) {
    a.addEventListener('click', function (ev) { if (!grid) return; ev.preventDefault(); window.papiroBusca(a.dataset.q); });
  });
  var par = new URLSearchParams(location.search).get('q');
  if (par && grid) { setTimeout(function () { window.papiroBusca(par); }, 50); }
  // busca do topo fora da home
  document.querySelectorAll('.hs').forEach(function (f) {
    f.addEventListener('submit', function (ev) { if (grid) { ev.preventDefault(); window.papiroBusca(f.q.value); } });
  });
  // abas da página de produto
  var tn = document.getElementById('tn');
  if (tn && 'IntersectionObserver' in window) {
    var links = tn.querySelectorAll('a'), mapa = {};
    links.forEach(function (a) { mapa[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (en.isIntersecting) { links.forEach(function (a) { a.classList.remove('on'); }); var a = mapa[en.target.id]; if (a) a.classList.add('on'); }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    Object.keys(mapa).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
  }
})();
(function(){var d=document.getElementById('dq');if(!d)return;var s=d.querySelectorAll('.dqt>.bn'),b=d.querySelectorAll('.dqd button'),i=0,t;if(!s.length)return;
function go(n){s[i].classList.remove('on');if(b[i])b[i].classList.remove('on');i=(n+s.length)%s.length;s[i].classList.add('on');if(b[i])b[i].classList.add('on');}
s[0].classList.add('on');function run(){clearInterval(t);if(s.length>1)t=setInterval(function(){go(i+1)},6500);}
b.forEach(function(x,n){x.onclick=function(){go(n);run();};});var pv=d.querySelector('.dqp'),nx=d.querySelector('.dqn');if(pv)pv.onclick=function(){go(i-1);run();};if(nx)nx.onclick=function(){go(i+1);run();};var sx=null;d.addEventListener('touchstart',function(ev){sx=ev.touches[0].clientX},{passive:true});d.addEventListener('touchend',function(ev){if(sx===null)return;var dx=ev.changedTouches[0].clientX-sx;if(Math.abs(dx)>45){go(i+(dx<0?1:-1));run();}sx=null;});d.addEventListener('mouseenter',function(){clearInterval(t)});d.addEventListener('mouseleave',run);run();})();
