# Osa 2: Anna tehtävä (kouluttajan ohje)

Aika: 9.30–10.15
Vetäjä: ehdotus: Kari esittelee TAKOAn, ja Matti ohjaa tehtävät ja purun. Osallistujien auttaminen jaetaan palveluittain: esimerkiksi Matti auttaa ChatGPT:n käyttäjiä ja Kari muita.
Osallistujan sivu: osa 2

## Tavoite

Osallistuja käyttää käsittelyohjetta asiakasviestiin ja tarkistaa tulosteen vertaamalla sitä viestiin. Hän tekee ohjeeseen yhden oman muutoksen ja tallentaa ohjeen. Hän osaa näyttää ohjeesta T:n ja A:n ja kertoa, miksi puuttuvat tiedot kysytään asiakkaalta. Osa vastaa kohtaan "antaa tehtävän".

## Aikataulu

| Aika | Mitä tapahtuu | Kuka |
|---|---|---|
| 9.30–9.38 | TAKOA käsittelyohjeen avulla | Kari |
| 9.38–9.53 | Tehtävä 1 | Matti ja Kari kiertävät auttamassa |
| 9.53–10.05 | Tehtävä 2 | Matti ja Kari kiertävät auttamassa |
| 10.05–10.15 | Purku | Matti |

## Ennen osaa

- Kokeile käsittelyohjetta omassa palvelussasi kaikilla kolmella viestillä. Tallenna tulosteet purkua ja varasuunnitelmaa varten.
- Heijastimelle tehdään ennen koulutusta ote tiedostosta h1-kasittelyohje.md suurella fontilla. Otteessa ovat vain TAUSTATIEDOT, TAVOITE, TÄRKEIN SÄÄNTÖ ja vaiheiden 1–3 otsikot. Tiedoston alkuosaa ei näytetä, koska kohta Kolme tarkistettavaa tietoa paljastaa tehtävän 1 vastauksen. Koko ohjeen voi näyttää vasta, kun osallistujat ovat kirjoittaneet oman listansa tehtävän 1 askeleessa 2.
- JSON-esimerkiksi valitaan toisen viestin tuloste, koska ensimmäisen viestin tuloste paljastaisi tehtävän 1 vastauksen.
- Paina viestikentässä kerran itse Shift+Enter (ks. Mitä on testattu).
- Paperia ja kyniä on varalla. Tiedosto oman-alan-esimerkit.md on auki oman viestityypin lisäharjoitusta varten.

## Kulku

### Alustus

Sano osan alussa, miten osa liittyy agenttiin: "Tässä osassa otatte käyttöön käsittelyohjeen. Se on agentin ohjeiden ensimmäinen versio. Kun tekoäly noudattaa ohjeita, se tekee tehtävän joka kerta samalla tavalla."

Kari näyttää viisi vaihetta yhdellä kuvalla noin kolmessa minuutissa. Vaiheiden nimet ovat samat kuin osallistujan sivulla. Alaotsikot kirjoitettiin osallistujan sivulle ja pohjaan `pohjat/takoa-kehote.md` uudelleen 15.11.2026, joten Kari tarkistaa ennen koulutusta, että kuvassa on samat alaotsikot. Esimerkkilauseet ovat tiedostossa `pohjat/takoa-kehote.md`. Sen jälkeen hän näyttää heijastimelta käsittelyohjeen: TAUSTATIEDOT on T, TAVOITE on A (mitä tuloksella pitää saada aikaan, ei vain tehtävä) ja TÄRKEIN SÄÄNTÖ on K: jos tieto puuttuu viestistä, tekoäly kirjaa sen puuttuvaksi eikä arvaa. Älä näytä vielä listaa kolmesta tarkistettavasta tiedosta. Viimeinen A tehdään, kun ohje tallennetaan tehtävän 2 lopussa. O näkyy vain kuvassa. Älä sano, milloin sitä harjoitellaan.

"Tekoäly tuottaa parempaa jälkeä, kun sitä ohjataan kuin osaavaa työkaveria eikä hakukonetta."
"K-vaiheessa tekoäly kysyy sinulta puuttuvat tiedot ennen kuin se tuottaa mitään."
"Käsittelyohjeessa tekoäly ei voi kysyä asiakkaalta. Siksi se kirjaa puuttuvat tiedot kenttään, ja sinä kysyt ne asiakkaalta."

Tehtävän 1 alussa Matti kertoo minuutissa kolme asiaa. Ohjeessa on kolme vaihetta: luokittele, poimi tiedot ja kirjoita vastausluonnos. JSON on lomake, jossa on kentän nimi ja sen perässä vastaus. Iltapäivän agentti tekee samat kolme vaihetta.

Diasarjan muistiinpanoissa neuvotaan tallentamaan ohje ChatGPT:n omaksi GPT:ksi tai Geminin Gemiksi. Tätä neuvoa ei käytetä. Henkilökohtaisilla tileillä ei voi luoda uusia GPT:itä, vanhat poistuvat 11.12.2026, ja Gemsit siirtyvät Skills-muotoon.

### Tehtävien aikana

- Tehtävä 1: puuttuvien tietojen lista on paperilla ennen kuin viesti annetaan tekoälylle. Viesti on rivin LIITÄ ASIAKKAAN VIESTI TÄHÄN tilalla, ja tuloste on lomake.
- Tehtävä 2: paperilla on yksi asia kummastakin kohdasta TAUSTATIEDOT ja TAVOITE. Ohjeessa on yksi muutos. Soljuman taustatiedot ovat ennallaan, ja kentät ovat samat kuin tehtävässä 1. Ohje on tallennettu tiedostoon. Kun tulosteet ovat valmiit, sano: "Aamun demossa luonnoksessa oli hinta, koska agentilla oli hinnasto. Käsittelyohjeessa hinnastoa ei ole, joten luonnos lupaa tarjouksen. Tiedot annetaan osassa 3."

### Purku

1. "Mitkä kolme tietoa puuttuivat, ja keksikö kenenkään tekoäly päivämäärän tai osallistujamäärän?" Haetaan: tekoäly voi arvata, vaikka ohje kieltää, ja sen huomaa vain lukemalla viestin itse.
2. "Mikä vaihe esti arvaamisen?" Haetaan K-vaihe (ks. Odotetut tulokset).
3. "Mihin omaan viestiin käyttäisit tätä ohjetta?" Haetaan yhteyttä omaan työhön. Jokainen kirjoittaa ohjeen viereen yhden oman viestityypin, joka liittyy aamulla paperille kirjoitettuun tehtävään. Kaksi osallistujaa sanoo omansa ääneen. Lisäharjoituksessa ohjeen voi muokata tälle viestityypille sopivaksi keksityin tiedoin.

Lopeta: "Tallennettu ohje on tapa antaa tehtävä. Iltapäivällä se on agentin määrityksen ydin."

## Odotetut tulokset

Kenttien nimet ja järjestys ovat aina samat. Arvojen sanamuoto saa vaihdella.

- Tehtävä 1 (Lehvikumpu Kiinteistöpalvelut Oy): luokka on tarjouspyyntö. Kentät osallistujia, ajankohta ja toteutustapa ovat null. Kentässä puuttuvat_tiedot ovat osallistujamäärä, ajankohta sekä lähi vai etä. Luonnos kysyy nämä kolme. Se ei ehdota päivää eikä kerro hintaa. Allekirjoitus on Riikka Lahtela, Soljuma Oy. Jos kentässä osallistujia tai ajankohta on arvo tai luonnos ehdottaa päivää, tekoäly on arvannut.
- Tehtävä 2 (Tilitoimisto Saldokas Oy): luokka tarjouspyyntö, osallistujia 12, ajankohta viikko 12 tiistai tai keskiviikko, toteutustapa lähi ja puuttuvat_tiedot tyhjä lista. Asiakas kysyy hintaa, mutta ohjeessa ei ole hinnastoa. Siksi oikea luonnos lupaa tarjouksen eikä mainitse hintaa. Jos luonnoksessa on hinta, tekoäly on keksinyt sen tai hakenut muualta. Hinnaston mukainen 1 380 € ilman arvonlisäveroa ei kuulu tähän luonnokseen. Osallistujat näkivät saman viestin aamun demossa. Demon luonnoksessa oli hinta, koska agentilla oli hinnasto. Ero sanotaan ääneen, kun tulosteet ovat valmiit (ks. Tehtävien aikana). Osallistujan muutos näkyy luonnoksessa.
- Vaihtelu tehtävässä 2: jos toteutustapa on tyhjä ja listassa on "lähi vai etä", tekoäly luki viestin tarkemmin kuin ohje vaatii. Ohjeen mukaan oma toimisto tarkoittaa lähikoulutusta. Tästä saa purkuun kysymyksen: kumpi on oikein, ja mistä sen näkee?
- Purkukysymys 2: vastaus on K eli Kysy ennen kuin tuotat. Tekoäly ei voi kysyä asiakkaalta. Siksi sääntö käskee kirjaamaan puuttuvan tiedon kenttään puuttuvat_tiedot, ja asiakaskoordinaattori kysyy sen. Lisävastaus: T auttoi, koska taustatiedot kertoivat, mitä tarjoukseen tarvitaan. Vastaus "ei mikään, tekoäly arvasi silti" on myös oikea havainto: sääntö ei takaa tulosta.
- Hankala viesti (lisäharjoitus): pääluokka on reklamaatio. Luonnos ei lupaa hyvitystä eikä alennusta eikä myönnä, että lasku on väärä. Puuttuvissa tiedoissa on ainakin se, mitä koulutuksen kestosta sovittiin, ajankohta viikon tarkkuudella sekä lähi vai etä.

## Yleisimmät jumit

1. Viesti on liitetty ennen ohjetta tai omana viestinään, ja tekoäly vastaa asiakkaalle suoraan. Pyydä avaamaan uusi keskustelu ja liittämään ensin ohje ja sitten viesti ohjeen viimeisen rivin tilalle. Viestin voi myös liittää ohjeen perään uudelle riville. Uusi rivi tulee näppäimillä Shift+Enter, koska pelkkä Enter lähettää viestin.
2. Tekoäly kirjoittaa lomakkeen ympärille selityksiä tai jättää kentän pois. Tämä kelpaa, kunhan kentät löytyvät. Jos JSON pelottaa, lue tuloste ääneen lomakkeena: "luokka: tarjouspyyntö, asiakas: Sanna Kivelä".
3. Tekoäly täyttää puuttuvan tiedon arvauksella. Tämä on osan tärkein havainto. Pyydä osallistujaa näyttämään kohta viestistä, ja nosta asia purkuun.
4. Tehtävässä 2 kentät muuttuvat. Osallistuja on muuttanut kohtaa TULOSTE tai luulee, että ohjeen muokkaaminen tarkoittaa kenttien muuttamista. Soljuman viesteissä muokataan vain sävyä, allekirjoitusta tai tavoitetta.
5. "Kun tekoäly löysi kolme puuttuvaa tietoa, tulosta ei tarvitse tarkistaa." Sama ohje voi seuraavalla kerralla arvata.

## Mitä on testattu

- Viestin liittämistä ohjeen perään uudelle riville kokeiltiin ChatGPT:n ilmaistunnuksella 13.11.2026 ensimmäisellä asiakasviestillä. Tuloste oli lomake samoilla kentillä. Muissa palveluissa tätä ei ole kokeiltu.
- Shift+Enteriä kokeiltiin ChatGPT:n viestikentässä 14.11.2026 Windowsin Chrome-selaimessa: kenttään tuli uusi rivi, eikä viesti lähtenyt. Näppäimiä ei painettu käsin, vaan ne lähetettiin testityökalulla. Paina ne siksi kerran itse.
- Ohjeeseen on lisätty kohta TAVOITE. Kokeile ohjetta uudelleen kaikilla kolmella viestillä ja varmista, että odotetut tulokset pitävät.
- Ei ole tarkistettu: palauttaako kukin neljästä palvelusta ilmaistunnuksella pelkän JSONin, mahtuvatko noin 600 sanan ohje ja viesti yhteen viestiin ja näkyykö JSON lomakkeena vai yhtenä rivinä.

## Jos aika loppuu

- Jos TAKOA venyy, Matti aloittaa tehtävän 1 joka tapauksessa klo 9.38. Loput TAKOAsta kerrotaan purussa.
- Jos tehtävä 2 jää kesken, yksi muutos ja tallennettu ohje riittävät.
- Purku lyhennetään neljään minuuttiin, mutta kysymys omasta viestistä kysytään joka tapauksessa. Tauko alkaa klo 10.15.
- Jos palvelu ei toimi, osallistuja tekee tehtävän parin koneella. Jos verkko kaatuu, Matti näyttää tallennetut tulosteet, ja osallistujat tekevät tehtävän 1 askeleet 1, 2 ja 5 paperilla.
