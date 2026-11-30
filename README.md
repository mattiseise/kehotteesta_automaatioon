# Kehotteesta automaatioon

Staattinen sivusto yhden päivän tekoälykoulutuksesta "Kehotteesta automaatioon" (2.12.2026 klo 8.30–15, kouluttajat Matti ja Kari). Tämä on **tilaajaversio**: se sisältää myös kouluttajan materiaalit. Osallistujille jaetaan vain osallistujan sivusto.

Sivusto toimii GitHub Pagesin alipolusta (`https://mattiseise.github.io/kehotteesta_automaatioon/`). Kaikki linkit ja resurssit ovat suhteellisia. Sivustossa ei ole palvelinpuolta.

## Rakenne

```
index.html                 tilaajan aloitussivu, neljä korttia
.nojekyll                  Jekyll pois päältä
assets/                    aloitussivun logo

osallistuja/               osallistujan sivusto (itsenäinen)
  index.html               yksi sivu, osat vaihtuvat URL-hashilla (#osa-1 ...)
  tiedostot/               liitteet sellaisinaan (md, txt, csv, pdf)
  assets/pages-shim.js     latausrajapinnan korvike (ks. alla)

esittely/                  koulutuskokonaisuuden esittely (kulku, diat, video, testitehtävät)
diat/esittajat/            esittäjien diat (21 kpl), itsenäinen
diat/luennoija/            päivän diat osallistujille osiin jaettuina (osa 0 Lämmittely 4 + luentodiat 37, EI muistiinpanoja);
                           katselimessa osanapit 0–4, ruudukko osittain; hash = dian numero (#28, Lämmittely #0.1)
diat/kouluttaja/           samat osiin jaetut diat puhujan muistiinpanoineen (Lämmittelyllä ei muistiinpanoja) (linkki vain kouluttajan pikalinkeistä)
diat/osa-0/ … osa-4/      osallistujan sivun osakohtaiset sarjat: osa 0 Lämmittely (tools/mallit/lammittely/),
                           osat 1–4 luentodioista 1–8, 9–14, 15–27 ja 28–37 (OSIEN_DIAT build.py:ssä)
  index.html               katselin
  slides/NN.html           yksittäiset diat
  assets/                  katselimen ja diojen skriptit, tyylit ja logo

kouluttaja/                kouluttajan ohjeet, käsikirjoitukset, lisäharjoitukset, aineisto (itsenäinen)
video/mita-agentit-ovat/   video "Mitä agentit ovat?" (yksi itsenäinen HTML-tiedosto puheraitoineen)
  index.html               hakemisto
  assets/                  navigaation tyyli ja logo

lahde/                     raakakopiot lähteistä (ks. alla)
tools/build.py             lähteistä sivustoksi
tools/mallit/              rakennuksen mallipohjat ja skriptit
```

Osallistujan sivun osa 0 (Lämmittely, 8.30–9.00) ja osien dialinkit lisätään rakennuksessa (`tools/mallit/osallistuja-osa0.html`, `lisaa_osa0` build.py:ssä); lähdesivuun ei tarvitse koskea. Dialinkit viittaavat kansioon `diat/osa-N/`, joten ne pitää siirtää mukana, kun osallistujaosio lohkotaan omaksi sivustokseen. Kouluttajien kuvat ovat `tools/mallit/kuvat/kouluttaja-<nimi>.jpg` (neliö, 640 px, ei metatietoja). Jos kuvaa ei ole, dialla ja sivulla näkyy kirjainruutu.

Jokainen osio (`osallistuja/`, `diat/esittajat/`, `diat/luennoija/`, `kouluttaja/`) on itsenäinen: se ei viittaa toisten osioiden tiedostoihin, ja sen tarvitsemat jaetut resurssit (logo, skriptit) ovat sen omassa `assets/`-kansiossa.

## Diaesityksen katselin

- Nuolinäppäimet, välilyönti, Page Up ja Page Down siirtävät diasta toiseen. Home ja End hyppäävät alkuun ja loppuun.
- `G` avaa ruudukkoyleiskatsauksen, `N` näyttää puhujan muistiinpanot, `F` vaihtaa koko ruudun.
- Kosketuslaitteella dioja pyyhkäistään, ja alapalkissa on napit.
- Dian numero on URL-hashissa, esimerkiksi `diat/luennoija/#9` avaa luentodian 9 ja `#0.2` Lämmittelyn toisen dian. Esittäjien dioissa hash on järjestysnumero.
- Dia (1920 × 1080) skaalautuu ikkunaan kuvasuhde säilyttäen.
- Animoiduissa dioissa (esittäjien diat 8, 9 ja 11) animaatio toistuu, kun dia avautuu. Dialla on painike "Toista animaatio". Jos selain pyytää vähemmän liikettä (`prefers-reduced-motion`), loppu­tila näytetään heti.

## Miten sivusto on rakennettu

Lähteenä on kaksi claude.ai-artifaktia:

1. Osallistujan sivusto: `https://claude.ai/artifact/6Cqu5ec9eBoXui2dBBvh27` (`index.html` ja `tiedostot/`).
2. Yhteinen Design-kanvas: `https://claude.ai/artifact/Xve1QnkQuwnUgwUiAZubfk`, versio 49 (`1794896650-7809`, 17.11.2026) (diat, luennoijan diat, kouluttajan sivut ja `canvas.json`).
3. Video: sarjakuvaesitysmoottorin repo `mattiseise/sarjakuvaesitys`, haara `esitys/mita-agentit-ovat` (17.11.2026, puheraidat commitissa `214df3b`). Rakennettu tiedosto `dist/mita-agentit-ovat/standalone.html` kopioidaan tiedostoksi `lahde/video/mita-agentit-ovat.html`. Rakennus lisää vain `noindex`-metan. Video lataa Reactin cdnjs.cloudflare.comista, joten se tarvitsee verkkoyhteyden.

Osallistujan sivusto otettiin sellaisenaan. Kaksi muutosta: `<meta name="robots" content="noindex">` ja `assets/pages-shim.js`. Alkuperäinen sivu tallentaa liitteet claude.ai:n omalla `window.claude.use('downloads')` -rajapinnalla, jota GitHub Pagesissa ei ole. Korvike tarjoaa saman rajapinnan tavallisella selaimen latauksella, joten lataa-painikkeet näkyvät ja toimivat.

Kanvaksen `.dc.html`-tiedostot muunnettiin staattisiksi sivuiksi (`tools/build.py`):

- `<x-dc>`, `<helmet>` ja komponenttiskripti poistettiin. Helmetin fontti- ja tyylilohkot siirrettiin `<head>`-osaan.
- Logo (`/_blob/...`) korvattiin tiedostolla `assets/logo-valkoinen.png`.
- Animaatiot (`{{ a.tN }}`-sidonnat ja diojen 8 ja 11 omat tilat) toteutetaan skriptillä `slide.js`. Se lisää luokan `on` määrätyillä ajoilla.
- Dioihin lisättiin `noindex`-meta ja skaalaus ikkunaan.
- Diojen järjestys ja otsikot tulevat `canvas.json`ista. Puhujan muistiinpanot ovat siellä kanvaksen muistilappuina: esittäjien dioilla `muistiinpano-NN` ja luennoijan dioilla `luento-puhe-NN`.
- Kouluttajan sivuille lisättiin yläreunan navigaatio ja hakemistosivu. Sivuja `sivu-alku` ja `sivu-osa-*` ei tuoda, koska ne ovat osallistujan sivun kopioita.

Tekstejä ei ole muokattu muuten kuin muuntamisen vaatimilta osin.

### Lähteet ja päivitys

`lahde/` sisältää raakakopiot: `canvas.json`, `diat/*.dc.html`, `luento/*.dc.html`, `kouluttaja/sivu-*.dc.html`, `osallistuja/` ja `assets/logo-valkoinen.png`. Kanvaksen ajoympäristön tiedostoja (`dc-runtime.js` ym.) ei ole mukana.

Lähteen alkuperäinen rakennus on tehty PC:llä. Kun kanvaksella tai osallistujan sivulla muokataan jotain:

1. Lataa muuttuneet tiedostot kanvaksesta ja artifaktista `lahde/`-kansioon samoille nimille.
2. Aja `python3 tools/build.py` (Python 3, vain standardikirjasto). Skripti kirjoittaa `index.html`, `assets/`, `diat/`, `kouluttaja/` ja `osallistuja/` uudelleen.
3. Tarkista sivusto paikallisesti (alla) ja tee commit.

## Paikallinen esikatselu alipolusta

```
mkdir /tmp/pages && ln -s "$PWD" /tmp/pages/kehotteesta_automaatioon
cd /tmp/pages && python3 -m http.server 8000
# http://localhost:8000/kehotteesta_automaatioon/
```

## Osallistujaosion lohkominen omaksi repokseen

`osallistuja/` toimii sellaisenaan omana sivustonaan: kopioi sen sisältö uuden repon juureen (`index.html`, `tiedostot/`, `assets/`), lisää `.nojekyll` ja ota Pages käyttöön. Mitään polkuja ei tarvitse muuttaa. Jos osallistuja-repoon ei haluta tilaajaversion hakukonekieltoa, poista `<meta name="robots">` tiedoston alusta.

## Sisältörajaukset

Sivusto ei sisällä osallistujien nimiä tai yrityksiä. Soljuma Oy ja sen henkilöt ovat keksittyä harjoitusaineistoa. Kaikilla sivuilla on `noindex`.

## Julkaisu

Repo on julkinen, ja sivusto on GitHub Pagesissa osoitteessa `https://mattiseise.github.io/kehotteesta_automaatioon/`. Kaikilla sivuilla on `noindex`, mutta osoite on kenen tahansa luettavissa. Sivusto päivitetään vain Matin pyynnöstä.

`tools/build.py` kirjoittaa tiedostot LF-rivinvaihdoin myös Windowsilla, joten rakennus ei muuta muuttumattomia tiedostoja.

## Upotus BC Pron sivulle (iframe)

Jokaisessa sivussa on upotustuki (`tools/mallit/upotus.js`, build.py lisää sen `<head>`iin). Upotettuna sivu lähettää korkeutensa upottavalle sivulle viestillä `{kehotteesta: 'korkeus', h, uusi}`.

- **Suositeltu upotuskoodi** on tiedostossa `tools/mallit/bc-pro-upotus.html`: iframe ja pieni skripti, joka säätää iframen korkeuden sisällön mukaan, kuittaa viestin ja vieritä kehyksen yläreunan näkyviin sivun vaihtuessa. Sisältää `allow="fullscreen" allowfullscreen`.
- **Vanha kiinteä iframe** (`height="3000" scrolling="no"`): kuittausta ei tule, joten sivuston muille sivuille vievät linkit aukeavat uuteen välilehteen. Muuten pitkien sivujen (osat 1-4, esittely, kouluttajan ohjeet) loppu leikkautuisi pois.
