(function () {
  // Contagem regressiva até a prova
  var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  document.querySelectorAll('[data-prova]').forEach(function (el) {
    var d = el.dataset.prova; if (!d) return;
    var p = d.split('-'), prova = new Date(+p[0], +p[1] - 1, +p[2]);
    var dias = Math.round((prova - hoje) / 864e5);
    if (dias > 1) el.textContent = 'Faltam ' + dias + ' dias para a prova';
    else if (dias === 1) el.textContent = 'A prova é amanhã';
    else if (dias === 0) el.textContent = 'A prova é hoje';
  });
  // Busca por cidade ou cargo
  var q = document.getElementById('q'); if (!q) return;
  var norm = function (t) { return (t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
  var cs = document.querySelectorAll('#grid .cc'), vazio = document.getElementById('empty');
  q.oninput = function () {
    var t = norm(q.value).trim(), n = 0;
    cs.forEach(function (c) {
      var ok = !t || t.split(/\s+/).every(function (w) { return norm(c.dataset.n).indexOf(w) > -1; });
      c.style.display = ok ? '' : 'none'; if (ok) n++;
    });
    vazio.style.display = n ? 'none' : 'block';
  };
})();
(function(){var q=document.getElementById('q');document.querySelectorAll('.chips a').forEach(function(a){a.onclick=function(ev){ev.preventDefault();if(!q)return;q.value=a.dataset.q;q.oninput&&q.oninput();document.querySelectorAll('.chips a').forEach(function(b){b.style.borderColor='';b.style.color=''});a.style.borderColor='var(--sun)';a.style.color='var(--sun)'}})})();
