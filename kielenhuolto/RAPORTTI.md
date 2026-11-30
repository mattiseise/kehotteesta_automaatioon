# Kielenhuolto: Kehotteesta automaatioon

Koulutus 2.12.2026. Muutokset ovat lähdehaarassa `folke/kielenhuolto`. Julkaistua sivustoa ei päivitetty tässä työssä. Lähteiden palautus rakennusympäristöön ja julkaisu tehdään sovitusti erikseen.

## 1. Kielenhuolto

- [Osallistujan opas, osat 1–4 ja lisäharjoitukset](https://mattiseise.github.io/kehotteesta_automaatioon/osallistuja/): sujuvoitin ohjeita ja tarkistin viittaukset aineistoon. Esimerkiksi ”Jos siinä on tieto, jota asiakas ei kirjoittanut, se on tekoälyn arvaus” → ”Merkitse tarkistettavaksi väite, jolle et löydä tukea asiakkaan viestistä tai käsittelyohjeen taustatiedoista.” Ohjeen taustatiedot ovat sallittu lähde.
- [Kouluttajan ohjeet](https://mattiseise.github.io/kehotteesta_automaatioon/kouluttaja/) ja [päivän diat](https://mattiseise.github.io/kehotteesta_automaatioon/diat/kouluttaja/): lyhensin raskaita virkkeitä, täsmensin tekijää ja selkeytin purkukysymyksiä. Esimerkiksi ”Missä agentti piti ja missä se petti?” → ”Missä agentti noudatti rajoja?” Tavoite ja esimerkit pysyivät ennallaan.
- [Lämmittely](https://mattiseise.github.io/kehotteesta_automaatioon/diat/osa-0/), [etusivu](https://mattiseise.github.io/kehotteesta_automaatioon/), [pikalinkit](https://mattiseise.github.io/kehotteesta_automaatioon/kouluttajat/), [tilaajadiat](https://mattiseise.github.io/kehotteesta_automaatioon/diat/esittajat/) ja [esittely](https://mattiseise.github.io/kehotteesta_automaatioon/esittely/): karsin toistoa ja täsmensin ohjeita. Esimerkiksi ”Puhujan muistiinpanot saa näkyviin N-näppäimellä” → ”Avaa puhujan muistiinpanot N-näppäimellä.”
- [Testiohje](pohjat/agentti-testit.md): selkeytin testaajalle näkyvää johdantoa. Testiviestien, korjausvirkkeiden ja muiden testattujen kehotteiden koodilohkoja ei muutettu.

## 2. Johdonmukaisuus

- Lämmittely, osien nimet ja koulutuksen määritelmä pidettiin yhtenäisinä. ”Aloitus” → ”Lämmittely” päiväohjelmassa. Soljuma Oy:n nimi, hinnat, tiedostonimet ja harjoitusaineisto säilyivät.
- [Lämmittelyn dia 4 ja opas](https://mattiseise.github.io/kehotteesta_automaatioon/diat/osa-0/#0.4): kirjautumisohje kertoo, että ChatGPT- tai Claude-tunnus tarvitaan iltapäivää varten. Aamulla voi edelleen saada apua myös Geminin kanssa. Gemien siirtymää ei kuvata yhtenä päivänä kaikille tileille: [Googlen ohje](https://support.google.com/gemini/answer/18560919?hl=fi).
- [Osan 3 polku A](https://mattiseise.github.io/kehotteesta_automaatioon/osallistuja/#osa-3): ”kaksi sivuviitettä” → ”kaksi lähdeviitettä”. Päätös voi löytyä raportin sivulta tai tietyn palaverin muistiinpanoista. Yhdenmukaistin tämän oppaassa, kouluttajan ohjeessa ja dioissa. Vastuuhenkilöksi kelpaa ”ei kirjattu”, kun lähde ei nimeä ketään.

## 3. Aikataulu

| Kohta | Ennen → nyt | Miksi |
| --- | --- | --- |
| [Tilaajadiat 2, 3 ja 5](https://mattiseise.github.io/kehotteesta_automaatioon/diat/esittajat/) | 295 min opetusaikaa → 320 min ohjelmaa lämmittely mukaan lukien, tauot ja lounas pois; osa 3 10.25–13.15 → kaksi jaksoa 10.25–11.30 ja 12.15–13.15; puhujan muistiinpanoissa aloitus klo 9 → 8.30 ja kaksi 10 min taukoa → 10 ja 15 min | Täsmää päivän ohjelmaan. |
| [Luennoijan käsikirjoitus, osa 1](luennoijan-diat/06-luennoijan-kasikirjoitus.md) | Koonti täsmäytetty kouluttajan minuuttijakoon: 5 + 12 + 3 + 5 + 2 + 3 min | Demo, purut ja tehtävät mahtuvat osan 30 minuuttiin. |
| [Päivän diat 12–15](https://mattiseise.github.io/kehotteesta_automaatioon/diat/kouluttaja/#12) | Tehtävän 1 aloitus 9.39 → 9.38; työaika 15 min | Sama kellonaika kuin kouluttajan ohjeessa. |
| [Päivän diat 20–24](https://mattiseise.github.io/kehotteesta_automaatioon/diat/kouluttaja/#20) | Polkujen työaika 10.41–11.15 → 10.40–11.10. Viimeistely 11.10–11.15 ja purku 11.15–11.25 | Polkujen tehtävät kestävät yhteensä 30 minuuttia; siirtymälle jää 5 min ennen lounasta. |
| [Tilaajadia 12 ja päivän diat 25–31](https://mattiseise.github.io/kehotteesta_automaatioon/diat/kouluttaja/#25) | 20 + 25 + 10 + 5 min -koonti täsmennetty: rakentaminen 20, testit 15, hankala asiakas 10, korjaus ja uusintatesti 10, purku 5 min | Korjaus tulee hankalan asiakkaan jälkeen, ei sitä ennen. |
| [Osa 4 ja kouluttajan tarkistuslista](kouluttajan-ohjeet/tarkistuslista.md) | Osa 4 näkyy kokonaisuutena 13.30–15.00. Aloitus ja agenttikortti 3 + 7 min, ei 15 min; lopetus kuuluu osaan klo 14.45–15.00 | Päivän rajat ja tehtävien kesto täsmäävät. |

## 4. Linkit ja rakenne

- Tarkistin julkaisuversiota vastaavasta Git-kopiosta 178 HTML-sivua ja 570 sisäistä viittausta (video-osion sivut pois), 159 diakehyksen kohdetta, 94 kopiointipainikkeen kohdetta ja 28 latausohjainta. Puuttuvia kohteita tai ankkureita ei löytynyt. Etusivu, kouluttajan pikalinkit ja ulkoinen Pedagoginen agenttiputki vastasivat HTTP 200.
- Oppaan upotetut ZIP-, DOCX- ja XLSX-tiedostot purkautuivat ehjinä. DOCX ja XLSX löytyvät oppaan **Pohjat ja aineisto** -kohdasta. Ne eivät ole rikki, vaikka niitä ei ole erillisinä tiedostoina Gitissä.
- HTML:n tagit, attribuutit ja skriptit, oppaan rakenteelliset otsikot ja merkinnät sekä Python-lähteen muu kuin tekstisisältö säilyivät. Kokeilin tämän repon rakennusskriptiä erillisessä kopiossa. Se ei tuo handoffin Markdown- ja diatekstejä automaattisesti julkaisuun. Ne pitää tuoda takaisin alkuperäisiin lähteisiin ja tarkistaa uudelleen julkaisun jälkeen.

## 5. Punainen lanka

- [Osa 1, tehtävä 2 ja Jos jumitut](https://mattiseise.github.io/kehotteesta_automaatioon/osallistuja/#osa-1): poistin tarkan hinnan jumiohjeesta. Kirjaa ensin tekoälyn vastaus, avaa sitten harjoitushinnasto. En muuttanut hinnastoa enkä oikeaa hintaa.
- [Osa 3, tehtävä 1](https://mattiseise.github.io/kehotteesta_automaatioon/osallistuja/#osa-3): osallistujan ennakkoon näkyvä onnistumiskriteeri ja dia 27 ohjaavat vertaamaan aamun listaan eivätkä luettele kolmea puuttuvaa tietoa. Tarkka vastaus jää kouluttajalle purkuun. Projektittomassa varareitissä jokainen testi alkaa uudesta keskustelusta, mutta hyväksyntä annetaan saman testin keskustelussa.
- [Osa 4, testaus](https://mattiseise.github.io/kehotteesta_automaatioon/osallistuja/#osa-4): myös projektiton varareitti käyttää eri keskustelua kullekin testille. Silloin edellisen testin vastaus ei ole seuraavan lähtötieto.
- ”Entä jos” -lisäharjoitus antaa huhtikuun kulusyyn osana valmista jatkotehtävää. Ohjeessa kerrotaan, että se tehdään vasta purun jälkeen. En poistanut syytä tai kaavaa itseopiskelijoilta. Tilaaja- ja kouluttajaversioiden vastausavaimet kuuluvat testaajille ja purkuun, eivät ennakkoon heijastettaviksi.
- Ohjelmien tilausrajoja, käyttöliittymätekstejä tai eri osallistujatilien toimivuutta ei testattu tässä kierroksessa. Ajastuksen lisäharjoituksen uusinta-ajo voi tuottaa tuplia, ellei tekijä määritä, miten jo käsitelty viesti tunnistetaan. En muuttanut tätä testatun kehotteen tai työnkulun sääntöä kielenhuollossa.
