# Kielenhuolto: Kehotteesta automaatioon (Folke, 30.11.–1.12.2026)

Tämä kansio on Folken muokattava kopio koulutuksen tekstilähteistä. Koulutus pidetään 2.12.2026. Matti haluaa, että Folke tekee kielenhuollon suoraan näihin tiedostoihin omalla Börje-kopiollaan. Claude tuo muutokset takaisin PC:n lähteisiin, rakentaa sivuston ja diat uudelleen ja julkaisee ne.

Julkaistu versio, josta näet, miltä tekstit näyttävät: https://mattiseise.github.io/kehotteesta_automaatioon/ ja kouluttajan pikalinkit https://mattiseise.github.io/kehotteesta_automaatioon/kouluttajat/

## Mitä korjataan

1. **Kieli.** Pois erityisesti oudot kielelliset rakenteet ja tönköt sanamuodot: käännösrakenteet, raskaat "ja että" -ketjut, turha passiivi, katkaistut käskyt ja kaikki, mikä kuulostaa koneelta. Merkitys ei muutu. Tekstit eivät pitene.
2. **Johdonmukaisuus.** Samat termit, osien nimet ja nimet kaikkialla.
3. **Aikataulu.** Päivä on 8.30–15: lämmittely 8.30–9.00, osa 1 9.00–9.30, osa 2 9.30–10.15, tauko 10.15–10.25, osa 3 10.25–11.30 ja 12.15–13.15, lounas 11.30–12.15, tauko 13.15–13.30, osa 4 13.30–15.00. Korjaa ristiriidat, mutta älä muuta itse aikataulua.
4. **Punainen lanka.** Miksi-kohdat, tehtävät ja diojen "Miksi teet nämä tehtävät?" -diat tukevat toisiaan. Mikään teksti ei kerro tehtävän vastausta etukäteen.

## Mitä tiedostot ovat

| Kansio | Mitä | Missä näkyy |
|---|---|---|
| `osallistujan-opas/` | Osien 1–4 tehtävät ja lisäharjoitukset (markdown) | Osallistujan opas |
| `kouluttajan-ohjeet/` | Kouluttajan ohjeet, ennakkoviesti, tarkistuslista, demon valmistelu | Kouluttajan ohjeet |
| `pohjat/` | Pohjat, joita osallistujat kopioivat tekoälylle | Opas, kohta Pohjat ja aineisto |
| `luennoijan-diat/luentodiat_data.py` | Päivän diojen tekstit ja puhujan muistiinpanot | Päivän diat 1–42 |
| `luennoijan-diat/06-luennoijan-kasikirjoitus.md` | Diojen käsikirjoitus kouluttajille | Kouluttajan pikalinkit, Diojen käsikirjoitus |
| `esittajan-diat/` | Tilaajan esittelydiat (`slides/*.html`) ja niiden puhujan muistiinpanot (`deck.json`) | Esittelydiat tilaajalle |

Lisäksi samassa haarassa repon omat pohjat, joita voi muokata suoraan:

- `tools/mallit/etusivu.html` (etusivu)
- `tools/mallit/kouluttajat.html` (kouluttajan pikalinkit)
- `tools/mallit/osallistuja-osa0.html` (oppaan osa 0, Lämmittely)
- `tools/mallit/lammittely/lammittely-0*.dc.html` (Lämmittelyn neljä diaa)
- `lahde/esittely/index.html` (koulutuskokonaisuuden esittely)

## Säännöt, jotta rakennus ei rikkoudu

- **Lue ensin `KIRJOITUSOHJE-lue-ensin.md`.** Siinä on oppaan markdown-rakenne. Rakentaja tunnistaa otsikot ja rivit tarkasti, joten nämä pysyvät sanasta sanaan ennallaan:
  - otsikoiden alut: `## Lupaus`, `## Miksi`, `## Tehtävä N:`, `### Jos teet tämän yksin`, `## Jos jumitut`, `## Jos ehdit`, `## Käsitteet`, `## Seuraavaksi` ja muut `##`-otsikot
  - rivien alut: `Aika:`, `Aikaa:`, `Tarvitset:`, `Onnistui, kun:`
  - merkintärivit: `POHJA:`, `AINEISTO:`, `KUVA:` ja `KAAVIO:`
  - tiedostonimet ja koodilohkojen rajat (```).
- **`luentodiat_data.py`:** muokkaa vain lainausmerkkien sisällä olevaa tekstiä. Numerot, sulut, pilkut ja avaimet pysyvät ennallaan, ja tiedoston pitää pysyä toimivana Pythonina. Dian teksti on lyhyt. Hahmon puhekuplassa (`"kupla"`) on enintään 8 sanaa.
- **HTML-tiedostot:** muokkaa vain tagien välistä tekstiä. Älä koske tageihin, attribuutteihin, tyyleihin tai skripteihin.
- **Pohjat:** koodilohkon teksti on kehote, jonka osallistuja liittää tekoälylle, ja se on testattu. Korjaa siitä vain selvä kielivirhe. Isoilla kirjoitetut osioiden nimet (esim. TAVOITE, RAJAT) ja paikanvaraajat (esim. KIRJOITA TÄHÄN …) pysyvät ennallaan.
- **Ennallaan pysyvät aina:** kellonajat ja kestot (paitsi ristiriidan korjaus), nimet (Soljuma Oy, Riikka, Matti, Kari, keksityt yritykset), tiedostonimet, hinnat (1 380 €, 2 380 €) ja agentin määritelmä "Agentti on tekoäly, jolle voi antaa tehtävän hoidettavaksi."
- **Ei mukana, älä muokkaa:** video ja sen tekstit sekä Soljuman aineisto (asiakasviestit, raportti, muistiinpanot, taulukot). Aineiston puutteet ja ristiriidat ovat tehtävien tarkoituksellinen osa.

## Palautus

1. Committaa muutokset haaraan `folke/kielenhuolto`, mieluiten yksi commit kansiota kohden, ja pushaa.
2. Kirjoita Slack-ketjuun lyhyt yhteenveto: mitä muutit, ja ne kohdat, joista et ollut varma tai joihin et koskenut tarkoituksella.
3. Jos et pysty pushaamaan haaraan, liitä muokatut tiedostot ketjuun samalla kansiorakenteella (zip).

Valmiina viimeistään 1.12.2026 aamupäivällä.
