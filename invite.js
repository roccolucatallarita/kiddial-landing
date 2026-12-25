// Pagina d'invito: https://kiddial.com/invite?c=NNNNNNNN
// Con l'app installata e il dominio verificato Android apre direttamente KidDial e questa pagina non si vede.
// Altrimenti il tasto apre l'app se c'è, o Google Play con il codice nel parametro `referrer`,
// che l'app legge al primo avvio. Nessun dato viene salvato o inviato da questo script.
(function () {
  'use strict';
  var all = function (sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); };
  // La prima lingua preferita tra quelle presenti nella pagina; altrimenti inglese.
  var texts = {};
  all('[data-lang]').forEach(function (e) { texts[e.dataset.lang] = e; });
  var lang = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''])
    .map(function (l) { return String(l).slice(0, 2).toLowerCase(); })
    .filter(function (l) { return Object.prototype.hasOwnProperty.call(texts, l); })[0] || 'en';
  document.documentElement.lang = lang;
  document.title = texts[lang].dataset.title;
  Object.keys(texts).forEach(function (l) { texts[l].hidden = l !== lang; });

  var values = new URLSearchParams(location.search).getAll('c');
  if (values.length !== 1 || !/^[0-9]{8}$/.test(values[0])) return;
  var code = values[0];
  all('[data-digits]').forEach(function (e) { e.textContent = code.slice(0, 4) + ' ' + code.slice(4); });
  all('[data-code]').forEach(function (e) { e.hidden = false; });
  all('[data-nocode]').forEach(function (e) { e.hidden = true; });

  var play = 'https://play.google.com/store/apps/details?id=com.kiddial&referrer=c%3D' + code;
  var ua = navigator.userAgent;
  // I browser interni di altre app (WebView) non capiscono intent: e mostrerebbero un errore.
  var full = /Android/i.test(ua) && !/; wv\)|FBAN|FBAV|Instagram/i.test(ua);
  var target = full
    ? 'intent://invite?c=' + code + '#Intent;scheme=kiddial;package=com.kiddial;S.browser_fallback_url=' + encodeURIComponent(play) + ';end'
    : play;
  all('[data-open]').forEach(function (e) { e.href = target; });
  // Una volta sola: tornando indietro dal Play la pagina resta ferma, con il tasto e il codice.
  if (full && !(history.state && history.state.tried)) {
    history.replaceState({ tried: true }, '');
    location.href = target;
  }
})();
