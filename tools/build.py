#!/usr/bin/env python3
"""Rakentaa sivuston lahde/-kansion raakakopioista (vain standardikirjasto).

Ajo repon juuresta:  python3 tools/build.py

Lähteet (kansio lahde/):
  canvas.json                      Design-kanvaksen järjestys, otsikot ja puhujan muistiinpanot
  diat/*.dc.html                   esittäjien diat (Main = dia 1, dia-02 ... dia-27)
  luento/*.dc.html                 luennoijan diat (luento-01 ... luento-42)
  kouluttaja/sivu-*.dc.html        kouluttajan sivut
  osallistuja/index.html + tiedostot/   osallistujan sivusto sellaisenaan
  video/<nimi>.html                sarjakuvaesitysmoottorin valmis video (standalone.html puheraitoineen)
  esittely/index.html              koulutuskokonaisuuden esittely (kopioidaan sellaisenaan)
  assets/logo-valkoinen.png        logo

Tulokset (kirjoitetaan yli): index.html, assets/, diat/, esittely/, kouluttaja/, osallistuja/, video/
Ei koske kansioihin lahde/ ja tools/.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAHDE = ROOT / 'lahde'
MALLIT = ROOT / 'tools' / 'mallit'
LOGO_BLOB = '/_blob/efed3696e0d96f7d44b8c687579618c8'
LOGO_TUMMA_BLOB = '/_blob/12cda3339e92a6bfd07a65590f3e6402'  # vaaleat diat (kanvaksen asset)
ROBOTS = '<meta name="robots" content="noindex">'


def lue(p):
    return Path(p).read_text(encoding='utf-8')


def kirjoita(p, teksti):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    # LF myös Windowsilla, jotta rakennus ei muuta jokaista tiedostoa gitissä.
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(teksti)


def tuo(lahde, kohde):
    kohde = Path(kohde)
    kohde.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(lahde, kohde)


def tyhjenna(p):
    p = Path(p)
    if p.exists():
        shutil.rmtree(p)


# ---------------------------------------------------------------- .dc.html -> staattinen

def pura_dc(src, nimi):
    """Palauttaa (otsikko, head-lisät, body). Kaataa rakennuksen, jos rakenne poikkeaa odotetusta."""
    t = re.search(r'<title>(.*?)</title>', src, re.S)
    h = re.search(r'<helmet>(.*?)</helmet>', src, re.S)
    b = re.search(r'</helmet>(.*?)</x-dc>', src, re.S)
    if not (t and h and b):
        sys.exit('Rakenne ei täsmää: ' + nimi)
    return t.group(1).strip(), h.group(1).strip(), b.group(1).strip()


def tarkista_jaannokset(teksti, nimi):
    for huono in ('{{', 'x-dc', 'support.js', '/_blob', '<helmet', 'DCLogic'):
        if huono in teksti:
            sys.exit('Jäännös "%s" tiedostossa %s' % (huono, nimi))


# Diakohtaiset animaatiokoukut (alkuperäisen komponentin renderVals-logiikka)
KOUKKU_AGENTTIDEMO = """window.DIA_ANIM = {
  render: function (aika) {
    var AA = [500, 1800, 3100, 4400, 5800, 8400], i = -1;
    AA.forEach(function (t, j) { if (aika >= t) i = j; });
    var mk = document.querySelector('.mk2');
    if (!mk) return;
    mk.style.left = i < 0 ? '114px' : (i * 282 + 114) + 'px';
    mk.style.opacity = i < 0 ? '0' : '1';
  }
};"""

# Käsittelyohjeen dia etenee esittäjän tahdissa kuudessa vaiheessa: viesti, ohje, tulosteen kentät,
# puuttuvat tiedot, vastausluonnos ja ihmisen tarkistus (slide.js lukee listan pysahdykset).
KOUKKU_H1 = """window.DIA_ANIM = { pysahdykset: [1500, 3900, 5900, 6700, 7200, 8000] };"""

KOUKKU_H3 = """window.DIA_ANIM = {
  times: [300, 4200],
  render: function (aika) {
    var M = [269, 284, 343, 243, 317, 213], KU = [237, 243, 256, 356, 250, 221];
    var pl = document.querySelectorAll('.pl'), kk = document.querySelectorAll('.kk'), lp = document.querySelectorAll('.lappu');
    var kasva = aika >= 300, kor = aika >= 4200;
    for (var i = 0; i < 6; i++) {
      var p = (i === 3 || i === 5) && kor;
      pl[2 * i].style.height = (kasva ? M[i] : 0) + 'px';
      pl[2 * i + 1].style.height = (kasva ? KU[i] : 0) + 'px';
      pl[2 * i + 1].style.background = p ? '#BBA53D' : '#1A0530';
      kk[i].style.color = p ? '#735D37' : '#4A4257';
    }
    for (var j = 0; j < lp.length; j++) lp[j].style.opacity = kor ? '1' : '0';
  }
};"""


def muunna_animaatio(body, nimi):
    """{{ a.tN }} -> at-N on (loppu­tila näkyy oletuksena, slide.js toistaa animaation)."""
    body = re.sub(r'\{\{\s*a\.t(\d+)\s*\}\}', r'at-\1 on', body)
    body = re.sub(
        r'<button type="button" class="toista" onClick="\{\{ animToiminto \}\}">\{\{ animNappi \}\}</button>',
        '<button type="button" class="toista" data-anim-btn>Toista animaatio</button>', body)
    koukku = ''
    if nimi.startswith('dia-08'):
        body = body.replace('left: {{ mk.left }}; opacity: {{ mk.op }}', 'left: 1524px; opacity: 1')
        koukku = KOUKKU_AGENTTIDEMO
    elif nimi.startswith('dia-09'):
        koukku = KOUKKU_H1
    elif nimi.startswith('dia-11'):
        M = [269, 284, 343, 243, 317, 213]
        KU = [237, 243, 256, 356, 250, 221]
        for i in range(6):
            p = i in (3, 5)
            body = body.replace('{{ hp.m%d }}' % i, '%dpx' % M[i])
            body = body.replace('{{ hp.k%d }}' % i, '%dpx' % KU[i])
            body = body.replace('{{ vari.k%d }}' % i, '#BBA53D' if p else '#1A0530')
            body = body.replace('{{ vari.l%d }}' % i, '#735D37' if p else '#4A4257')
        body = body.replace('{{ lappu }}', '1')
        koukku = KOUKKU_H3
    return body, koukku


def dia_sivu(src, nimi, logo_polku):
    otsikko, helmet, body = pura_dc(src, nimi)
    body = body.replace(LOGO_BLOB, logo_polku).replace(LOGO_TUMMA_BLOB, logo_polku.replace('logo-valkoinen', 'logo-tumma'))
    body, koukku = muunna_animaatio(body, nimi)
    sivu = (
        '<!doctype html>\n<html lang="fi">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + ROBOTS + '\n'
        '<title>' + otsikko + '</title>\n' + helmet + '\n'
        '<style>html,body{height:100%;margin:0;overflow:hidden;background:#FFFFFF}</style>\n'
        '</head>\n<body>\n' + body + '\n'
        + ('<script>\n' + koukku + '\n</script>\n' if koukku else '')
        + '<script src="../assets/slide.js"></script>\n</body>\n</html>\n')
    tarkista_jaannokset(sivu, nimi)
    return sivu, otsikko


# ---------------------------------------------------------------- diaesitykset

def jarjestys(canvas, sivu_id, tunnistin):
    return [k for k in canvas['order'] if canvas['boards'][k]['page'] == sivu_id and tunnistin(k)]


def muistiinpano(canvas, avain, taulu):
    n = canvas['notes'].get(avain)
    if not n:
        return ''
    # varmistus: muistiinpano on taulun alla samassa sarakkeessa
    if n['x'] != taulu['x'] or not (0 < n['y'] - taulu['y'] <= 1300):
        print('VAROITUS: muistiinpano %s ei osu tauluun' % avain)
    t = n['text']
    return re.sub(r'^Puhujan muistiinpano:\s*', '', t)


def rakenna_diat(canvas, sivu_id, lahdekansio, tunnistin, nimiavain, kohde, otsikko, tekija_kuvaus, muistiinpanot=True,
                 valinta=None, paluu=('../../index.html', 'Etusivu')):
    """muistiinpanot=False: osallistujan versio, puhujan muistiinpanoja ei kirjoiteta sivulle lainkaan.
    valinta: diojen järjestysnumerot (1-pohjainen) kanvaksen järjestyksessä, kun tehdään osakohtainen sarja.
    lahdekansio=None: avaimet ovat Path-olioita (Lämmittely-diat tools/mallit/lammittely/)."""
    tyhjenna(kohde)
    if lahdekansio is None:
        avaimet = list(sivu_id)
    else:
        avaimet = jarjestys(canvas, sivu_id, tunnistin)
    numerot = list(range(1, len(avaimet) + 1))
    if valinta is not None:
        numerot = [i for i in numerot if i in valinta]
    dias = []
    for n, i in enumerate(numerot, 1):
        k = avaimet[i - 1]
        if lahdekansio is None:
            src = kouluttajakuvat(lue(k), '../assets/', 330, kohde / 'assets')
            sivu, nimi = dia_sivu(src, k.name, '../assets/logo-valkoinen.png')
            nimi = re.sub(r'^[^:]*:\s*', '', nimi)
            nootti = ''
        else:
            src = lue(LAHDE / lahdekansio / k)
            sivu, _ = dia_sivu(src, k, '../assets/logo-valkoinen.png')
            taulu = canvas['boards'][k]
            nimi = re.sub(r'^\d+\.\s*', '', taulu['title'])
            nootti = muistiinpano(canvas, nimiavain % i, taulu) if muistiinpanot else ''
        kirjoita(kohde / 'slides' / ('%02d.html' % n), sivu)
        dias.append({'src': 'slides/%02d.html' % n, 'title': nimi, 'note': nootti})
    # katselin
    for f in ('slide.js', 'viewer.js', 'viewer.css'):
        tuo(MALLIT / f, kohde / 'assets' / f)
    tuo(LAHDE / 'assets' / 'logo-valkoinen.png', kohde / 'assets' / 'logo-valkoinen.png')
    tuo(LAHDE / 'assets' / 'logo-tumma.png', kohde / 'assets' / 'logo-tumma.png')
    data = json.dumps({'title': otsikko, 'slides': dias}, ensure_ascii=False).replace('</', '<\\/')
    kirjoita(kohde / 'index.html', katselin(otsikko, tekija_kuvaus, data, paluu))
    return len(dias), sum(1 for d in dias if d['note'])


OSAT_META = {
    0: ('Lämmittely', '8.30–9.00', '#5F596C'),
    1: ('Mitä agentit ovat?', '9.00–9.30', '#6B4FD8'),
    2: ('Anna tehtävä', '9.30–10.15', '#96650A'),
    '3a': ('Anna tiedot', '10.25–11.30', '#0F766E'),
    '3b': ('Anna rajat ja testaa', '12.15–13.15', '#0F766E'),
    4: ('Oma agentti', '13.30–15.00', '#B4235A'),
}


def paivan_diat(canvas, osat, muistiinpanot):
    """Koulutuspäivän diat osittain: osa 0 = Lämmittelyn omat diat (tunnus 0.1, 0.2 ...),
    osat 1-4 = luentodiat kanvaksen numeroin (OSIEN_DIAT). Palauttaa listan sarjan dioista."""
    luento = jarjestys(canvas, 'luentodiat', lambda k: k.startswith('luento-'))
    diat = []
    for osa in osat:
        if osa == 0:
            for j, polku in enumerate(sorted(LAMMITTELY.glob('lammittely-*.dc.html')), 1):
                diat.append({'lahde': polku, 'osa': 0, 'nro': '0.%d' % j, 'note': ''})
        else:
            for i in OSIEN_DIAT[osa]:
                k = luento[i - 1]
                note = muistiinpano(canvas, 'luento-puhe-%02d' % i, canvas['boards'][k]) if muistiinpanot else ''
                diat.append({'lahde': k, 'osa': osa, 'nro': str(i), 'note': note})
    return diat


def kirjoita_sarja(canvas, kohde, otsikko, kuvaus, diat, paluu=('../../index.html', 'Etusivu')):
    """Kirjoittaa osiin jaetun diasarjan (katselin näyttää osat ja ruudukon osittain)."""
    tyhjenna(kohde)
    ulos = []
    for n, d in enumerate(diat, 1):
        # Dia 6 toistaa lämmittelyn ja videon. Säilytä muiden diojen numerot ja URL-osoitteet.
        if d['osa'] == 1 and d['nro'] == '6':
            continue
        if isinstance(d['lahde'], Path):
            src = kouluttajakuvat(lue(d['lahde']), '../assets/', 330, kohde / 'assets')
            sivu, nimi = dia_sivu(src, d['lahde'].name, '../assets/logo-valkoinen.png')
            nimi = re.sub(r'^[^:]*:\s*', '', nimi)
        else:
            sivu, _ = dia_sivu(lue(LAHDE / 'luento' / d['lahde']), d['lahde'], '../assets/logo-valkoinen.png')
            nimi = re.sub(r'^\d+\.\s*', '', canvas['boards'][d['lahde']]['title'])
        kirjoita(kohde / 'slides' / ('%02d.html' % n), sivu)
        ulos.append({'src': 'slides/%02d.html' % n, 'title': nimi, 'note': d['note'], 'osa': d['osa'], 'nro': d['nro']})
    for f in ('slide.js', 'viewer.js', 'viewer.css'):
        tuo(MALLIT / f, kohde / 'assets' / f)
    tuo(LAHDE / 'assets' / 'logo-valkoinen.png', kohde / 'assets' / 'logo-valkoinen.png')
    tuo(LAHDE / 'assets' / 'logo-tumma.png', kohde / 'assets' / 'logo-tumma.png')
    osat = list(dict.fromkeys(d['osa'] for d in ulos))   # päivän järjestyksessä (osa 3 kahtena puoliskona)
    meta = [{'nro': o, 'nimi': OSAT_META[o][0], 'aika': OSAT_META[o][1], 'vari': OSAT_META[o][2]} for o in osat]
    data = json.dumps({'title': otsikko, 'slides': ulos, 'osat': meta}, ensure_ascii=False).replace('</', '<\\/')
    kirjoita(kohde / 'index.html', katselin(otsikko, kuvaus, data, paluu))
    return len(ulos), sum(1 for d in ulos if d['note'])


def katselin(otsikko, kuvaus, data, paluu=('../../index.html', 'Etusivu')):
    return """<!doctype html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{robots}
<title>{otsikko}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/viewer.css">
</head>
<body>
<main class="esitys" aria-label="{otsikko}">
<div class="lava"><iframe id="dia" title="Dia" tabindex="0" allow="fullscreen"></iframe></div>
<div class="palkki" role="toolbar" aria-label="Diaesityksen ohjaus">
<a class="etusivu" href="{paluu_href}">{paluu_nimi}</a>
<button type="button" id="edellinen" aria-label="Edellinen dia">Edellinen</button>
<span class="laskuri" id="laskuri" aria-live="polite"></span>
<button type="button" id="seuraava" aria-label="Seuraava dia">Seuraava</button>
<span class="otsikko" id="otsikko"></span>
<span class="ohje">Nuolet, välilyönti, Home, End</span>
<button type="button" id="ruudukko-nappi" aria-pressed="false" title="Ruudukko (G)">Ruudukko</button>
<button type="button" id="muist-nappi" aria-pressed="false" title="Puhujan muistiinpanot (N)">Muistiinpanot</button>
<button type="button" id="koko-nappi" title="Koko ruutu (F)">Koko ruutu</button>
</div>
<section class="muist" id="muist" aria-label="Puhujan muistiinpano">
<h2>Puhujan muistiinpano</h2>
<p class="aika" id="muist-aika"></p>
<p id="muist-teksti"></p>
</section>
</main>
<div class="ruudukko" id="ruudukko" role="dialog" aria-label="Diojen ruudukko">
<h2>{kuvaus} <button type="button" id="ruudukko-sulje">Sulje</button></h2>
<div class="rivi"></div>
</div>
<script type="application/json" id="dia-data">{data}</script>
<script src="assets/viewer.js"></script>
</body>
</html>
""".format(robots=ROBOTS, otsikko=html.escape(otsikko), kuvaus=html.escape(kuvaus), data=data,
           paluu_href=html.escape(paluu[0]), paluu_nimi=html.escape(paluu[1]))


# ---------------------------------------------------------------- kouluttaja

KOULUTTAJA_SIVUT = [
    # lähdetiedosto, tulostiedosto, nimi, kuvaus
    ('sivu-kouluttaja.dc.html', 'ohjeet.html', 'Kouluttajan ohjeet',
     'Tarkistuslista, päivän aikataulu ja osakohtaiset ohjeet kouluttajille.'),
    ('sivu-kasikirjoitus-1.dc.html', 'kasikirjoitus-1.html', 'Diojen käsikirjoitukset (1/3)',
     'Dioilla näytettävä ja sanottava sisältö, ensimmäinen osa.'),
    ('sivu-kasikirjoitus-2.dc.html', 'kasikirjoitus-2.html', 'Diojen käsikirjoitukset (2/3)',
     'Diojen käsikirjoitukset, toinen osa.'),
    ('sivu-kasikirjoitus-3.dc.html', 'kasikirjoitus-3.html', 'Diojen käsikirjoitukset (3/3)',
     'Diojen käsikirjoitukset, kolmas osa.'),
    ('sivu-lisaharjoitukset.dc.html', 'lisaharjoitukset.html', 'Lisäharjoitukset',
     'Harjoitukset, joita osallistuja voi tehdä päivän jälkeen.'),
    ('sivu-aineisto.dc.html', 'aineisto.html', 'Pohjat ja aineisto',
     'Päivän pohjat ja Soljuma Oy:n harjoitusaineisto.'),
]


def kouluttaja_nav(aktiivinen):
    rivit = ['<nav class="ko-nav" aria-label="Kouluttajan materiaali"><span class="ko-tunniste">Kouluttajan materiaali</span>',
             '<a href="index.html"%s>Hakemisto</a>' % (' aria-current="page"' if aktiivinen == 'index.html' else ''),
             '<a href="ajolista.html">Ajolista</a>']
    for _, ulos, nimi, _k in KOULUTTAJA_SIVUT:
        rivit.append('<a href="%s"%s>%s</a>' % (ulos, ' aria-current="page"' if ulos == aktiivinen else '', html.escape(nimi)))
    rivit.append('</nav>')
    return ''.join(rivit)



def taulukko_otsikot(body):
    """Lisää jokaiseen taulukon soluun data-otsikko sarakkeen otsikosta, jotta kapealla näytöllä
    rivit voidaan näyttää kortteina (tyylit tools/mallit/nav.css)."""
    def taulu(m):
        t = m.group(0)
        thead = re.search(r'<thead>(.*?)</thead>', t, re.S)
        if not thead:
            return t
        otsikot = [re.sub(r'<[^>]+>', '', h).strip() for h in re.findall(r'<th[^>]*>(.*?)</th>', thead.group(1), re.S)]
        def rivi(r):
            i = [0]
            def solu(c):
                n = i[0]; i[0] += 1
                if n >= len(otsikot) or 'data-otsikko' in c.group(0):
                    return c.group(0)
                return '<td data-otsikko="%s"' % html.escape(otsikot[n], quote=True)
            return re.sub(r'<td(?=[\s>])', solu, r.group(0))
        return re.sub(r'<tr[\s>].*?</tr>', rivi, t, flags=re.S)
    return re.sub(r'<table[\s>].*?</table>', taulu, body, flags=re.S)

def rakenna_kouluttaja():
    kohde = ROOT / 'kouluttaja'
    tyhjenna(kohde)
    for lahde_nimi, ulos, nimi, _k in KOULUTTAJA_SIVUT:
        src = lue(LAHDE / 'kouluttaja' / lahde_nimi)
        otsikko, helmet, body = pura_dc(src, lahde_nimi)
        body = body.replace(LOGO_BLOB, 'assets/logo-valkoinen.png')
        body = taulukko_otsikot(body)
        body, ruutuja = re.subn(r'<li>\[( |x)\] (.*?)</li>',
                                lambda m: '<li class="tarkistus"><label><input type="checkbox" class="tarkistus-ruutu"%s><span>%s</span></label></li>'
                                % (' checked' if m.group(1) == 'x' else '', m.group(2)), body, flags=re.S)
        body, rivi_ruutuja = re.subn(r'(?m)^- \[( |x)\] (.*)$',
                                     lambda m: '<label class="tarkistus-rivi"><input type="checkbox" class="tarkistus-ruutu"%s><span>%s</span></label>'
                                     % (' checked' if m.group(1) == 'x' else '', m.group(2)), body)
        ruutuja += rivi_ruutuja
        if ulos == 'lisaharjoitukset.html':
            def vaiheet(m):
                return re.sub(r'<li>(.*?)</li>',
                              lambda l: '<li class="tarkistus-vaihe"><label><input type="checkbox" class="tarkistus-ruutu"><span>%s</span></label></li>' % l.group(1),
                              m.group(0), flags=re.S)
            body, vaihe_n = re.subn(r'<ol>.*?</ol>', vaiheet, body, flags=re.S)
            ruutuja += body.count('tarkistus-vaihe')
        if ruutuja:
            body += '\n<script src="assets/tarkistus.js"></script>'
        sivu = ('<!doctype html>\n<html lang="fi">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + ROBOTS + '\n'
                '<title>' + otsikko + '</title>\n' + helmet + '\n'
                '<link rel="stylesheet" href="assets/nav.css">\n</head>\n<body>\n'
                + kouluttaja_nav(ulos) + '\n' + body + '\n</body>\n</html>\n')
        tarkista_jaannokset(sivu, lahde_nimi)
        kirjoita(kohde / ulos, sivu)
    kortit = ''.join(
        '<a class="kortti" href="%s"><h2>%s</h2><p>%s</p></a>' % (ulos, html.escape(nimi), html.escape(k))
        for _, ulos, nimi, k in KOULUTTAJA_SIVUT)
    kirjoita(kohde / 'index.html', """<!doctype html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{robots}
<title>Kouluttajan materiaali</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/nav.css">
<style>
body{{margin:0;background:#F2F2F2;color:#1A0530;color-scheme:light;font-family:'Montserrat',Arial,sans-serif;font-size:17px;line-height:1.6}}
main{{max-width:900px;margin:0 auto;padding:32px 20px 64px;display:flex;flex-direction:column;gap:28px}}
img{{width:auto;height:52px;display:block;align-self:flex-start}}
h1{{margin:0;font-size:clamp(34px,6vw,56px);line-height:1.1}}
p{{margin:0}}
.pieni{{font-size:14px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#5A3FC4}}
.kortit{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));gap:14px}}
.kortti{{display:flex;flex-direction:column;gap:8px;padding:22px;background:#FFFFFF;color:#1A0530;text-decoration:none;transition:background-color .2s cubic-bezier(.2,0,0,1),color .2s cubic-bezier(.2,0,0,1)}}
.kortti:nth-child(2n){{background:#FFFFFF}}
.kortti h2{{margin:0;font-size:22px;line-height:1.25}}
.kortti p{{font-size:15.5px;color:#4A4257}}
.kortti:hover,.kortti:focus-visible{{background:#1A0530;color:#FFFFFF}}
.kortti:hover p,.kortti:focus-visible p{{color:#F2F2F2}}
.kortti:focus-visible{{outline:3px solid #5A3FC4;outline-offset:3px}}
</style>
</head>
<body>
{nav}
<main>
<img src="assets/logo-tumma.png" alt="Business College Pro" height="52">
<div><p class="pieni">Kouluttajille</p><h1>Kouluttajan materiaali</h1></div>
<p>Kouluttajan omat sivut: ohjeet, käsikirjoitukset, lisäharjoitukset sekä pohjat ja aineisto. Osallistujalle jaetaan vain osallistujan sivusto.</p>
<div class="kortit">{kortit}</div>
</main>
</body>
</html>
""".format(robots=ROBOTS, nav=kouluttaja_nav('index.html'), kortit=kortit))
    tuo(MALLIT / 'nav.css', kohde / 'assets' / 'nav.css')
    tuo(MALLIT / 'tarkistus.js', kohde / 'assets' / 'tarkistus.js')
    tuo(LAHDE / 'assets' / 'logo-valkoinen.png', kohde / 'assets' / 'logo-valkoinen.png')
    tuo(LAHDE / 'assets' / 'logo-tumma.png', kohde / 'assets' / 'logo-tumma.png')
    return len(KOULUTTAJA_SIVUT) + 1


# ---------------------------------------------------------------- osallistuja

# Luentodiojen jako osallistujan sivun osiin (kanvaksen numerot, ks. puhujan muistiinpanojen kellonajat).
OSIEN_DIAT = {1: range(1, 10), 2: range(10, 17), '3a': range(17, 25), '3b': range(25, 32), 4: range(32, 43)}
# Päivän osat diasarjoissa ja osallistujan sivulla. Osa 3 on kahtena puoliskona, koska lounas jakaa sen.
OSA_JARJESTYS = [0, 1, 2, '3a', '3b', 4]
OSA_PUOLISKO = {'3a': 'Osa 3, alkupuoli', '3b': 'Osa 3, loppupuoli'}


def osan_otsikko(osa):
    return '%s: %s' % (OSA_PUOLISKO.get(osa, 'Osa %s' % osa), OSAT_META[osa][0])
LAMMITTELY = MALLIT / 'lammittely'
KUVAT = MALLIT / 'kuvat'
KOULUTTAJAT = {'matti': 'Matti', 'kari': 'Kari'}


def kouluttajakuvat(teksti, polku, koko, kohde_assets):
    """<!--KUVA:x--> tai {{KUVA:x}} -> kouluttajan kuva (tools/mallit/kuvat/kouluttaja-x.jpg) tai kirjainruutu, jos kuvaa ei vielä ole."""
    for avain, nimi in KOULUTTAJAT.items():
        kuva = KUVAT / ('kouluttaja-%s.jpg' % avain)
        if kuva.exists():
            tuo(kuva, kohde_assets / kuva.name)
            osa = ('<img src="%s%s" alt="%s" width="%d" height="%d" style="width:%dpx;height:%dpx;object-fit:cover;display:block">'
                   % (polku, kuva.name, nimi, koko, koko, koko, koko)) if koko else '<img src="%s%s" alt="%s" width="96" height="96">' % (polku, kuva.name, nimi)
        else:
            osa = ('<div aria-hidden="true" style="width:%dpx;height:%dpx;background:#5F596C;color:#FFFFFF;font-size:%dpx;font-weight:700;'
                   'display:flex;align-items:center;justify-content:center">%s</div>' % (koko, koko, koko // 2, nimi[0])) if koko \
                else '<span class="kirjain" aria-hidden="true">%s</span>' % nimi[0]
        teksti = teksti.replace('<!--KUVA:%s-->' % avain, osa).replace('{{KUVA:%s}}' % avain, osa)
    return teksti



def osan_diat_linkki(osa, maara):
    nimi = {'3a': 'Alkupuolen diat', '3b': 'Loppupuolen diat'}.get(osa, 'Osan diat')
    return ('<a class="osan-diat" href="../diat/osa-%s/"><b>%s</b><span>%d diaa. Voit seurata niitä koulutuksen aikana '
            'ja kerrata osan jälkikäteen.</span></a>' % (osa, nimi, maara))


def lisaa_osa0(src, diamaarat):
    """Lämmittely (osa 0) osallistujan sivulle: alkunäkymän rivi, oma näkymä, valitsimen linkki ja osien dialinkit."""
    paiva = '<a class="o0" href="#alku"><span>Päivä</span></a>'
    nolla = '<a class="o0" href="#osa-0"><span class="nro">0</span><span class="nimi"> Lämmittely</span></a>'
    if src.count(paiva) < 4:
        sys.exit('osallistuja: valitsimen Päivä-linkkiä ei löydy')
    valitsin = re.search(r'<nav class="valitsin".*?</nav>', src, re.S).group(0)
    src = src.replace(paiva, paiva + nolla)
    oma = re.sub(r' aria-current="page"', '', valitsin).replace(paiva, paiva + nolla.replace('href="#osa-0"', 'href="#osa-0" aria-current="page"'))
    vanha_rivi = '<li class="tauko">Aloitus 8.30–9.00: työkalut auki ja lyhyt lämmittely</li>'
    uusi_rivi = ('<li class="o0"><a class="rivi" href="#osa-0"><span class="nro">0</span><span class="mita"><b>Lämmittely</b>'
                 '<span>Työkalut auki, kouluttajat, päivän kulku ja yhdessä katsottava video Mitä agentit ovat?</span></span><span class="kello">8.30–9.00</span></a></li>')
    if vanha_rivi not in src:
        sys.exit('osallistuja: alkunäkymän aloitusriviä ei löydy')
    src = src.replace(vanha_rivi, uusi_rivi)
    artikkeli = kouluttajakuvat(lue(MALLIT / 'osallistuja-osa0.html').strip(), 'assets/', 0, ROOT / 'osallistuja' / 'assets')
    artikkeli = artikkeli.replace('{{VALITSIN}}', oma).replace('{{DIAT}}', osan_diat_linkki(0, diamaarat[0]))
    osa1 = '<article class="sivu o1 nakyma" id="osa-1"'
    if osa1 not in src:
        sys.exit('osallistuja: osan 1 näkymää ei löydy')
    src = src.replace(osa1, artikkeli + '\n' + osa1, 1)
    for osa in (1, 2, '3a', '3b', 4):
        i = src.find('id="osa-%s"' % osa)
        j = src.find('<div class="sisus">', i)
        if i < 0 or j < 0:
            sys.exit('osallistuja: osan %s sisusta ei löydy' % osa)
        j += len('<div class="sisus">')
        src = src[:j] + osan_diat_linkki(osa, diamaarat[osa]) + src[j:]
    return src


def rakenna_osallistuja(diamaarat):
    kohde = ROOT / 'osallistuja'
    tyhjenna(kohde)
    src = lue(LAHDE / 'osallistuja' / 'index.html')
    # Ainoat muutokset: robots-meta ja Pages-korvike lataus-rajapinnalle (ks. assets/pages-shim.js).
    # Etusivu-linkki vie osallistujien etusivulle (tilaajan esittely ja kouluttajan materiaali eivät ole siellä linkitettyinä).
    lisays = (ROBOTS + '<script src="assets/pages-shim.js"></script><script src="assets/etusivu-linkki.js" defer></script>'
              '<link rel="icon" type="image/png" sizes="192x192" href="assets/favicon.png">'
              '<link rel="icon" href="assets/favicon.ico" sizes="any">'
              '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">')
    if '<head>' not in src:
        sys.exit('osallistuja/index.html: <head> puuttuu')
    src = src.replace('<head>', '<head>' + lisays, 1)
    # BC Pron vaalea variaatio: ylikirjoitus viimeisen tyylilohkon perään. Tumma logo säilyy valkoisessa ylapalkissa.
    brandi = '<style id="brandi">\n' + lue(MALLIT / 'osallistuja-brandi.css') + '</style>'
    paa = src.rfind('</style>')
    if paa < 0:
        sys.exit('osallistuja/index.html: </style> puuttuu')
    src = src[:paa + len('</style>')] + brandi + src[paa + len('</style>'):]
    src = lisaa_osa0(src, diamaarat)
    for huono in ('/_blob', 'support.js', 'x-dc'):
        if huono in src:
            sys.exit('osallistuja/index.html: jäännös ' + huono)
    kirjoita(kohde / 'index.html', src)
    shutil.copytree(LAHDE / 'osallistuja' / 'tiedostot', kohde / 'tiedostot')
    tuo(MALLIT / 'pages-shim.js', kohde / 'assets' / 'pages-shim.js')
    tuo(MALLIT / 'etusivu-linkki.js', kohde / 'assets' / 'etusivu-linkki.js')
    for f in ('favicon.png', 'favicon.ico', 'apple-touch-icon.png'):
        tuo(LAHDE / 'assets' / f, kohde / 'assets' / f)
    tuo(LAHDE / 'assets' / 'logo-valkoinen.png', kohde / 'assets' / 'logo-valkoinen.png')
    return len(list((kohde / 'tiedostot').iterdir()))


# ---------------------------------------------------------------- video

def rakenna_video():
    """lahde/video/<nimi>.html -> video/<nimi>/index.html. Muutokset: robots-meta ja BC Pron ilme (tools/mallit/video-brandi.css)."""
    kohde = ROOT / 'video'
    tyhjenna(kohde)
    n = 0
    for src in sorted((LAHDE / 'video').glob('*.html')):
        t = lue(src)
        if '<head>' not in t:
            sys.exit('%s: <head> puuttuu' % src.name)
        if '</head>' not in t:
            sys.exit('%s: </head> puuttuu' % src.name)
        brandi = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&amp;display=swap">'
                  '<style id="brandi">\n' + lue(MALLIT / 'video-brandi.css') + '</style>')
        t = t.replace('</head>', brandi + '</head>', 1)
        # Paluulinkki sivuston etusivulle videon yläpuolelle (React-juuren ulkopuolelle).
        if t.count('<div id="agp-root">') != 1:
            sys.exit('%s: agp-root puuttuu' % src.name)
        t = t.replace('<div id="agp-root">', '<nav class="bc-paluu" aria-label="Sivusto"><a href="../../index.html">Etusivu</a>'
                      '<a class="bc-uusi" href="./" target="_blank" rel="noopener" hidden>Avaa omaan ikkunaan</a></nav>'
                      '<script>(function(){var k=false;try{k=window.self!==window.top}catch(e){k=true}'
                      'var fs=!!(document.fullscreenEnabled||document.webkitFullscreenEnabled);'
                      'if(k&&!fs){var a=document.querySelector(".bc-uusi");if(a)a.hidden=false;}})();</script><div id="agp-root">', 1)
        # BC Pron ohje: ei emojeja painikkeissa.
        for emoji in ('\U0001F507 \u00c4\u00e4ni pois', '\U0001F50A \u00c4\u00e4ni p\u00e4\u00e4ll\u00e4'):
            t = t.replace(emoji, emoji[2:])
        kirjoita(kohde / src.stem / 'index.html', t.replace('<head>', '<head>' + ROBOTS, 1))
        n += 1
    return n


# ---------------------------------------------------------------- esittely

def rakenna_esittely():
    """lahde/esittely/index.html -> esittely/index.html sellaisenaan (koulutuskokonaisuuden esittely tilaajille)."""
    kohde = ROOT / 'esittely'
    tyhjenna(kohde)
    t = lue(LAHDE / 'esittely' / 'index.html')
    if ROBOTS not in t:
        t = t.replace('<head>', '<head>' + ROBOTS, 1)
    kirjoita(kohde / 'index.html', t)


# ---------------------------------------------------------------- etusivu

def rakenna_kouluttajat():
    """Kouluttajien pikalinkit (ei linkitetty osallistujien etusivulta)."""
    tyhjenna(ROOT / 'kouluttajat')
    tuo(MALLIT / 'kouluttajat.html', ROOT / 'kouluttajat' / 'index.html')


def rakenna_etusivu():
    tuo(MALLIT / 'etusivu.html', ROOT / 'index.html')
    tuo(LAHDE / 'assets' / 'logo-valkoinen.png', ROOT / 'assets' / 'logo-valkoinen.png')
    (ROOT / '.nojekyll').write_text('', encoding='utf-8')


FAVICONIT = ('favicon.png', 'favicon.ico', 'apple-touch-icon.png')


def lisaa_faviconit():
    """BC Pron symboli välilehden kuvakkeeksi kaikille sivuille (ei diojen sisäsivuille, jotka näkyvät katselimen kehyksessä)."""
    for f in FAVICONIT:
        tuo(LAHDE / 'assets' / f, ROOT / 'assets' / f)
    n = 0
    for sivu in ROOT.rglob('*.html'):
        osat = sivu.relative_to(ROOT).parts
        if osat[0] in ('lahde', 'tools') or 'slides' in osat:
            continue
        t = lue(sivu)
        if 'rel="icon"' in t or '<head>' not in t:
            continue
        ylos = '../' * (len(osat) - 1)
        linkit = ('<link rel="icon" type="image/png" sizes="192x192" href="%sassets/favicon.png">'
                  '<link rel="icon" href="%sassets/favicon.ico" sizes="any">'
                  '<link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">') % (ylos, ylos, ylos)
        kirjoita(sivu, t.replace('<head>', '<head>' + linkit, 1))
        n += 1
    return n


def lisaa_upotus():
    """Upotustuki (tools/mallit/upotus.js) jokaisen sivun <head>iin: korkeusviesti upottavalle sivulle ja
    varatie kiinteäkorkuiselle iframelle. Ei diojen sisäsivuille, jotka näkyvät katselimen omassa kehyksessä."""
    skripti = lue(MALLIT / 'upotus.js')
    if '</script' in skripti:
        sys.exit('upotus.js: ei saa sisältää </script')
    lisays = '<script>' + skripti + '</script>'
    n = 0
    for sivu in ROOT.rglob('*.html'):
        osat = sivu.relative_to(ROOT).parts
        if osat[0] in ('lahde', 'tools') or 'slides' in osat:
            continue
        t = lue(sivu)
        if 'kehotteesta: \'korkeus\'' in t or '<head>' not in t:
            continue
        kirjoita(sivu, t.replace('<head>', '<head>' + lisays, 1))
        n += 1
    return n



def lisaa_ai_merkinta():
    """Lisää työpajamateriaaleihin alatunniste. Ei muuta liitteitä eikä videoita."""
    for nimi in ('ai-modified.png', 'ai-merkinta.css'):
        tuo(MALLIT / nimi, ROOT / 'assets' / nimi)
    sivut = [ROOT / 'index.html', ROOT / 'osallistuja' / 'index.html',
             ROOT / 'kouluttajat' / 'index.html', *sorted((ROOT / 'kouluttaja').glob('*.html'))]
    diat = {dia for sarja in (ROOT / 'diat').iterdir()
            if sarja.name != 'esittajat' for dia in (sarja / 'slides').glob('*.html')}
    for sivu in sivut + sorted(diat):
        t = lue(sivu)
        ylos = '../' * (len(sivu.relative_to(ROOT).parts) - 1)
        css = '<link rel="stylesheet" href="' + ylos + 'assets/ai-merkinta.css">\n'
        merkki = (
            '<div class="ai-merkinta">'
            '<span class="ai-merkki"><img src="' + ylos + 'assets/ai-modified.png" '
            'alt="AI Modified" width="2501" height="1668"></span>'
            '<span>Materiaalin laatimisessa on käytetty tekoälyä apuna.</span></div>')
        if sivu in diat:
            t, n = re.subn(r'(<div class="dia"[^>]*>)', lambda m: m[1] + '\n' + merkki, t, count=1)
        else:
            if sivu == ROOT / 'osallistuja' / 'index.html':
                loppu = '</main>'
            else:
                loppu = '</footer>' if '</footer>' in t else ('</main>' if '</main>' in t else '</body>')
            idx = t.rindex(loppu) + (len(loppu) if loppu == '</main>' else 0)
            t = t[:idx] + '\n' + merkki + '\n' + t[idx:]
            n = 1
        if n != 1 or '</head>' not in t:
            sys.exit('AI-merkinnän paikka puuttuu: ' + str(sivu))
        kirjoita(sivu, t.replace('</head>', css + '</head>', 1))


def main():
    canvas = json.loads(lue(LAHDE / 'canvas.json'))
    tyhjenna(ROOT / 'diat')
    n1, m1 = rakenna_diat(
        canvas, 'diat', 'diat', lambda k: k.startswith('dia-') or k == 'Main.dc.html', 'muistiinpano-%02d',
        ROOT / 'diat' / 'esittajat', 'Esittäjien diat · Kehotteesta automaatioon', 'Esittäjien diat')
    # Koko päivän diat osiin jaettuina (osa 0 Lämmittely + luentodiat 1-42). Luentodioilla säilyy kanvaksen numero,
    # jota käsikirjoitukset käyttävät (esim. "Dia 28"); URL-hash on sama numero (#28), Lämmittelyllä #0.1 ...
    luento_n = len(jarjestys(canvas, 'luentodiat', lambda k: k.startswith('luento-')))
    kaikki = set()
    for r in OSIEN_DIAT.values():
        if kaikki & set(r):
            sys.exit('Osien diat menevät päällekkäin')
        kaikki |= set(r)
    if kaikki != set(range(1, luento_n + 1)):
        sys.exit('Osien diat eivät kata luentodioja 1-%d' % luento_n)
    n2, m2 = kirjoita_sarja(canvas, ROOT / 'diat' / 'luennoija', 'Diat · Kehotteesta automaatioon', 'Diat',
                            paivan_diat(canvas, OSA_JARJESTYS, False))
    # Kouluttajan versio samoista dioista puhujan muistiinpanoineen (linkki vain kouluttajan pikalinkeistä).
    n3, m3 = kirjoita_sarja(canvas, ROOT / 'diat' / 'kouluttaja', 'Kouluttajan diat · Kehotteesta automaatioon',
                            'Kouluttajan diat', paivan_diat(canvas, OSA_JARJESTYS, True))
    # Osallistujan sivun osakohtaiset sarjat (ilman muistiinpanoja).
    diamaarat = {}
    if (ROOT / 'diat' / 'osa-3').exists():
        shutil.rmtree(ROOT / 'diat' / 'osa-3')   # osa 3 on nyt kahtena sarjana (osa-3a, osa-3b)
    for osa in OSA_JARJESTYS:
        diamaarat[osa], _ = kirjoita_sarja(
            canvas, ROOT / 'diat' / ('osa-%s' % osa), '%s · Kehotteesta automaatioon' % osan_otsikko(osa),
            osan_otsikko(osa), paivan_diat(canvas, [osa], False),
            paluu=('../../osallistuja/#osa-%s' % osa, 'Takaisin osaan %s' % str(osa)[0]))
    k = rakenna_kouluttaja()
    # Ajolista: koko päivä aikajärjestyksessä (lähde: uusi-runko/rakenna_ajolista.py PC:llä)
    if (LAHDE / 'kouluttaja' / 'ajolista.html').exists():
        tuo(LAHDE / 'kouluttaja' / 'ajolista.html', ROOT / 'kouluttaja' / 'ajolista.html')
    o = rakenna_osallistuja(diamaarat)
    v = rakenna_video()
    rakenna_esittely()
    rakenna_etusivu()
    rakenna_kouluttajat()
    f = lisaa_faviconit()
    u = lisaa_upotus()
    lisaa_ai_merkinta()
    print('Esittäjien diat: %d (muistiinpano %d)' % (n1, m1))
    print('Luennoijan diat osallistujille: %d (muistiinpano %d)' % (n2, m2))
    print('Luennoijan diat kouluttajille: %d (muistiinpano %d)' % (n3, m3))
    print('Osien diat: ' + ', '.join('osa %s: %d' % (o, diamaarat[o]) for o in OSA_JARJESTYS))
    print('Kouluttajan sivut: %d' % k)
    print('Osallistujan liitteet: %d' % o)
    print('Videot: %d' % v)
    print('Faviconit: %d sivua' % f)
    print('Upotustuki: %d sivua' % u)


if __name__ == '__main__':
    main()
