# Kirjoitusohje: uuden rungon osasivut

Tämä ohje koskee kansion `uusi-runko` osatiedostoja. Sama muoto on rakennusskriptin syöte, joten otsikot ja merkinnät kirjoitetaan täsmälleen näin. Malli: `osa-2-anna-tehtava.md`. Runko ja perustelut: `../17-runko-nelja-osaa.md`.

## Mistä on kyse

Koulutus "Kehotteesta automaatioon" 2.12.2026 klo 8.30–15, noin 22 aikuista osallistujaa, enimmäkseen yrittäjiä. Suurin osa käyttää tekoälyä päivittäin, kaksi on vasta kokeillut. Nykyinen aineisto (kansio `../release`) on liian raskas: 7 osiota, 30 tehtävää ja noin 12 000 sanaa tehtävätekstiä 295 minuutin päivään. Uudessa rungossa on neljä selkeästi erotettua osaa, ja kaikki nojaavat yhteen määritelmään:

> Agentti on tekoäly, jolle voi antaa tehtävän hoidettavaksi.

Osat: 1 Mitä agentit ovat? (9.00–9.30), 2 Anna tehtävä (9.30–10.15), 3 Anna tiedot ja rajat (alkupuoli 10.25–11.30, loppupuoli 12.15–13.15), 4 Oma agentti (13.30–15.00).

Tehtävä on tiivistää ja järjestää uudelleen. Uutta sisältöä ei keksitä. Se, mitä tehtävässä tehdään, mikä on onnistumisen ehto ja mitä aineisto väittää palveluiden toiminnasta, pysyy ennallaan. Keksitty harjoitusyritys Soljuma Oy, sen aineisto, kehotepohjat, agentin määritys ja testit säilyvät sanatarkasti: niihin viitataan, niitä ei kirjoiteta uudelleen.

## Tiedoston muoto

```
# Osa N: Nimi
Aika: 9.30–10.15
Korostus: antaa tehtävän

## Lupaus
(yksi virke: mitä osallistujalla on kädessään tämän osan jälkeen)

## Määritelmän kohta
(yksi tai kaksi virkettä: mihin määritelmän kohtaan osa vastaa)

## Miksi
(enintään kolme virkettä)

## Kouluttaja näyttää
(vain jos osassa on alustus tai demo. Luettelorivit muodossa "- X Nimi: ydin" tai tavallisia luettelorivejä, ja yksi virke siitä, mitä kouluttaja näyttää ja kauanko se kestää.)

## Valitse polku
(vain jos osassa on vaihtoehtoiset tehtävät. Kaksi riviä: "- A Nimi: yksi virke siitä, kenelle polku sopii." ja "- B Nimi: …")

## Tehtävä 1: Nimi
Aikaa: 10 minuuttia
Tarvitset: yksi rivi
1. Askel.
POHJA: h1-kasittelyohje
KUVA: cg-ohje-viestikentassa.png
2. Askel.
Onnistui, kun: yksi virke.

## Jos jumitut
- kohta
## Jos ehdit
- Nimi: yksi virke.
## Käsitteet
- Käsite: yhden virkkeen selitys.

## Seuraavaksi
(yksi virke seuraavaan osaan)
```

Säännöt:

- Rivi `Korostus:` kertoo, mikä määritelmän kohta sivulla korostetaan. Arvot: `koko`, `antaa tehtävän`, `hoidettavaksi`, `voi antaa`.
- Vaihtoehtoisten polkujen tehtävät numeroidaan kirjaimella: `## Tehtävä A1: …`, `## Tehtävä A2: …`, `## Tehtävä B1: …`. Sivu näyttää kerrallaan yhden polun.
- `POHJA: nimi` tulee sen askeleen perään, jossa pohja kopioidaan. Nimi on tiedoston nimi kansiosta `../release/pohjat` ilman päätettä. Sivu näyttää pohjan avattavana ja kopioitavana, joten pohjan tekstiä ei kirjoiteta osatiedostoon eikä kopioimista selitetä.
- `KUVA: tiedosto.png` tulee sen askeleen perään, jota kuva havainnollistaa. Käytettävissä ovat kansion `../release/kuvat` 13 kuvaa (cg-*.png). Kuvatekstiä ei kirjoiteta. Kuvat ovat ChatGPT:stä.
- `AINEISTO: tiedosto` tulee sen askeleen perään, jossa osallistuja avaa Soljuman aineistotiedoston (kansio `../release/aineisto/soljuma`). Sivu tekee siitä linkin.
- Mikä tahansa muu toisen tason otsikko (esimerkiksi `## Jos käytät Claudea` tai `## Jos palvelussasi ei ole projekteja`) näkyy sivulla suljettuna kohtana. Käytä sellaista vain, kun nykyinen aineisto sisältää palvelukohtaisen eron, jota ilman tehtävä ei onnistu.
- Tehtävässä on enintään 8 askelta. Askel on yksi virke, korkeintaan kaksi.

## Rajat

- Näkyvän tekstin (otsikoista Lupaus…viimeinen Tehtävä) ja suljetun tekstin enimmäismäärät osatiedostoa kohti (rakennusskriptin tavalla laskettuna, näkyvä / suljettu): osa 1 400 / 350, osa 2 420 / 350, osa 3a 530 / 400, osa 3b 500 / 460, osa 4 470 / 400. Rajoja väljennettiin 14.11.2026 noin 15 %, koska tiukat rajat pakottivat yhdistämään virkkeitä. Selkeä virke menee lyhyyden edelle: pitkä yhdistelmävirke pilkotaan, kysymys kirjoitetaan kysymykseksi ja esimerkki omaksi virkkeekseen. Rajoja nostettiin, jotta testatut ChatGPT-askeleet ja palvelukohtaiset varaukset pysyvät näkyvissä. Vaihtoehtoisista poluista lasketaan pidempi. Merkintärivejä POHJA, KUVA ja AINEISTO ei lasketa.
- Suljetut kohdat (Jos jumitut, Jos ehdit, Käsitteet ja muut suljetut otsikot) yhteensä enintään 300 sanaa.
- Jos kaikki nykyiset askeleet eivät mahdu, yhdistä ja karsi niin, että olennainen teko ja tarkistus säilyvät. Kerro raportissa, mitä jätit pois.

## Kieli

- Luontevaa suomea, sinuttelu, lyhyet kokonaiset virkkeet. Ei tiivistettyä perustelukieltä, ei katkaistuja käskyjä (ei "Ota aika."), ei ajatusviivoja, ei emojeja.
- Painikkeet ja kentät sanotaan niiden näkyvällä nimellä. Ei sanoja klikkaa, napsauta tai valikosta: kirjoita paina, avaa, valitse.
- Ei kouluttajien nimiä (kirjoita kouluttaja). Ei sanoja portti, putki, katkos, B-osa, pikatesti. Ei sanaa Custom GPT eikä n8n.
- Tiedostojen ja kenttien nimet kirjoitetaan sellaisinaan (esimerkiksi asiakasviesti-1.txt, puuttuvat_tiedot).
- Älä lisää uusia väitteitä siitä, miten ChatGPT, Claude tai muu palvelu toimii. Käytä nykyisen aineiston sanamuotoja painikkeista ja rajoista (esimerkiksi ChatGPT:n ilmaistunnuksen tiedostosääntö ja projektin ohjeiden 8 000 merkin raja).

## Raportti

Tiedoston polku, sanamäärät (näkyvä ja suljettu), mistä nykyisestä tehtävästä kukin uusi tehtävä on tehty, mitä jätit pois ja kohdat, joissa tiivistäminen on riski.
