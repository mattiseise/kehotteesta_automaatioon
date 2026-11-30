/* Upotus toisen sivuston iframeen (esim. pro.bc.fi). build.py lisää tämän jokaisen sivun <head>iin.
   1. Sivu kertoo upottavalle sivulle korkeutensa viestillä {kehotteesta: 'korkeus', h, uusi}.
   2. Jos upottava sivu vastaa {kehotteesta: 'kuittaus'}, se säätää iframen korkeuden: linkit aukeavat kehyksessä.
   3. Jos kuittausta ei tule (vanha, kiinteäkorkuinen iframe), sivuston muille sivuille vievät linkit
      aukeavat uuteen välilehteen, jotta pitkien sivujen loppu ei leikkaudu pois. */
(function () {
  'use strict';
  var k = false;
  try { k = window.self !== window.top; } catch (e) { k = true; }
  if (!k) return;
  var de = document.documentElement;
  de.classList.add('upotettu');
  var kuitattu = false, uusi = true, viimeisin = 0;

  function korkeus() {
    var b = document.body;
    if (!b) return 0;
    var y = window.pageYOffset || 0, ala = 0;
    for (var i = 0; i < b.children.length; i++) {
      var el = b.children[i], cs = getComputedStyle(el);
      if (cs.position === 'fixed' || cs.display === 'none' || el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
      var r = el.getBoundingClientRect();
      if (r.height > 0) ala = Math.max(ala, r.bottom + y + (parseFloat(cs.marginBottom) || 0));
    }
    var bs = getComputedStyle(b);
    return Math.ceil(ala + (parseFloat(bs.paddingBottom) || 0) + (parseFloat(bs.borderBottomWidth) || 0) + (parseFloat(bs.marginBottom) || 0));
  }
  function laheta() {
    var h = korkeus();
    if (!h || (h === viimeisin && !uusi)) return;
    viimeisin = h;
    try { window.parent.postMessage({ kehotteesta: 'korkeus', h: h, uusi: uusi }, '*'); } catch (e) { /* ei vastaanottajaa */ }
    uusi = false;
  }
  var ajastin = null;
  function pian() { clearTimeout(ajastin); ajastin = setTimeout(laheta, 60); }

  window.addEventListener('message', function (e) {
    if (e.source !== window.parent || !e.data || e.data.kehotteesta !== 'kuittaus') return;
    if (!kuitattu) { kuitattu = true; de.classList.add('upotettu-auto'); }
  });
  window.addEventListener('load', function () {
    laheta();
    // Fontit, kuvat ja skriptien piirtämä sisältö voivat muuttaa korkeutta vielä latauksen jälkeen.
    var n = 0, v = setInterval(function () { laheta(); if (++n > 12) clearInterval(v); }, 250);
  });
  window.addEventListener('resize', pian);
  window.addEventListener('hashchange', function () { uusi = true; pian(); });
  document.addEventListener('DOMContentLoaded', function () {
    laheta();
    if (window.ResizeObserver) new ResizeObserver(pian).observe(document.body);
    if (window.MutationObserver) new MutationObserver(pian).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'hidden', 'open', 'style'] });
  });
  document.addEventListener('toggle', pian, true);

  // Varatie kiinteäkorkuiselle iframelle: toiselle sivulle vievä linkki uuteen välilehteen.
  document.addEventListener('click', function (e) {
    if (kuitattu || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.target || a.hasAttribute('download')) return;
    var u;
    try { u = new URL(a.href, location.href); } catch (er) { return; }
    if (u.origin !== location.origin || u.pathname === location.pathname) return;
    e.preventDefault();
    window.open(u.href, '_blank', 'noopener');
  }, true);
})();
