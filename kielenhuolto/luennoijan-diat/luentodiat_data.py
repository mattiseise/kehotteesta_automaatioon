# -*- coding: utf-8 -*-
"""Luennoijan diojen tekstit. Ulkoasu on tiedostossa rakenna_luentodiat.py.

Tässä tiedostossa muokataan vain lainausmerkkien sisällä olevia tekstejä. Rakenne (sulut, pilkut, numerot,
tyyppikirjaimet ja merkintöjen lajit) pidetään ennallaan.

OSIOT on päivän rakenne: otsikot, minuutit, vetäjät ja kouluttajalle kirjoitettu kuvaus. Sitä lukee myös
paivita_kasikirjoituksen_taulukot.py, joten sen muotoa ei muuteta.
DIAT on se, mitä esityksessä näkyy ja sanotaan: dian pinta ("ruutu"), puhujan muistiinpano ("puhe") ja
paikanvaraajahahmo ("hahmo"). Puhujan muistiinpanon ensimmäinen rivi (kellonaika ja vetäjä) lasketaan
OSIOT-monikosta, joten sitä ei kirjoiteta tähän.
KESTOT on tehtävän kesto minuutteina sellaisena kuin se on osallistujan sivulla (tai kouluttajan aikataulussa,
kun tehtävä on jaettu kahdelle dialle). Se näkyy dian yläotsikossa.
"""

# Dian tyypin nimi, joka näkyy dian sisältölaatikon yläreunassa.
TYYPIT = {"A": "Osan aloitus", "M": "Tehtävien tavoite", "T": "Tehtävä", "P": "Purku", "S": "Siirtymä", "D": "Kouluttaja näyttää", "": "Sisältö"}

# (osio, kello, [ (nro, tyyppi, otsikko, minuutit, kuka, sisältö, merkinnät) ])
# merkinnät: lista pareja (laji, teksti); laji = tarina | kasite | valmis | huomio
OSIOT = [
 ("Osa 1: Mitä agentit ovat?", "9.00–9.30", [
  (1, "", "Kehotteesta automaatioon", "0–2", "Kari vetää", "Kari toivottaa osallistujat tervetulleiksi ja esittelee yhdellä lauseella päivän aiheen ja kouluttajat.", []),
  (2, "", "Mikä agentti on?", "2–5", "Kari vetää", "Agentti on tekoäly, jolle voi antaa tehtävän hoidettavaksi. Katsokaa demosta kolme asiaa: mikä tehtävä annettiin, mitä agentti teki itse ja missä ihminen päätti.",
   [("kasite", "Agentista käytetään samaa määritelmää koko päivän.")]),
  (3, "M", "Miksi teet nämä tehtävät?", "2–5", "Kari vetää", "Ennen demoa Kari kertoo, mitä osan kolmesta tehtävästä opitaan. Demossa näet, mitä agentti tekee itse. Hintakysymyksessä näet, mistä tekoäly ottaa vastauksen ilman tietoja. Paperille kirjoitettu tehtävä on iltapäivällä oman agentin aihe.", []),
  (4, "D", "Demo: Agentti käyttää tietokonetta", "5–17", "Matti näyttää demon, Kari päättää hyväksyntäkohdassa", "Agentti saa tavoitteen, tekee vaiheet itse ja pysähtyy pyytämään hyväksynnän. Matti näyttää demon suoraan ruudulta, eikä sen aikana näytetä diaa.",
   [("huomio", "Demo on ehdotus. Työkalu, vetäjä ja demon tehtävä ovat vielä päättämättä."), ("huomio", "Jos demo ei käynnisty kahdessa minuutissa, näytetään tallenne.")]),
  (5, "P", "Mitä näit?", "17–20", "Kari vetää", "Kari kysyy, mikä tehtävä agentille annettiin, mitä se teki itse ja missä ihminen päätti. Lopuksi hän sanoo, että agentille annetaan tehtävä, mutta ei avaimia kaikkeen. Sen jälkeen hän kertoo, mistä agentti tehdään: kielimalli on vain aivot, ja agentiksi se muuttuu, kun sille annetaan muitakin asioita.", []),
  (6, "", "Päivän neljä osaa", "17–20", "Kari vetää", "Kari kertoo päivän neljä osaa lyhyesti. Ensin katsotaan, mitä agentit ovat. Sitten otetaan käyttöön ohjeet, joiden mukaan tekoäly tekee tehtävän. Sen jälkeen tekoälylle annetaan tiedot ja rajat. Lopuksi jokainen tekee oman agentin.",
   [("huomio", "Tämä dia tehdään uutena. Siinä ovat määritelmä ja jokaisen osan oma väri.")]),
  (7, "T", "Tehtävä 2: Kysy hintaa ilman hinnastoa", "20–25", "Kari vetää, Matti kiertää neuvomassa", "Kysy tekoälyltä Soljuman koulutuspäivän hintaa antamatta sille hinnastoa. Vertaa vastausta sitten hinnastoon.", []),
  (8, "P", "Mistä vastaus tuli?", "25–27", "Kari vetää", "Kenenkään vastaus ei tullut Soljuman hinnastosta, koska tekoälyllä ei ollut sitä. Tehtävän voi antaa hoidettavaksi vasta, kun annat tiedot.",
   [("huomio", "Testissä 13.11.2026 ChatGPT ei keksinyt hintaa. Siksi purkua ei rakenneta keksityn hinnan varaan."),
    ("kasite", "Keksitty vastaus tarkoittaa uskottavaa vastausta, jolla ei ole lähdettä.")]),
  (9, "T", "Tehtävä 3: Kirjoita tehtävä agentille", "27–30", "Kari vetää, Matti kiertää neuvomassa", "Minkä toistuvan työtehtävän haluaisit antaa agentin hoidettavaksi? Kirjoita se paperille yhdellä virkkeellä ilman nimiä. Paperi otetaan esiin osassa 4.", []),
 ]),
 ("Osa 2: Anna tehtävä", "9.30–10.15", [
  (10, "A", "Osa 2: Anna tehtävä", "0–1", "Kari vetää", "Tässä osassa käsitellään määritelmän kohtaa ”antaa tehtävän”. Osan lopussa sinulla on tallessa oma käsittelyohje.", []),
  (11, "", "TAKOA", "1–8", "Kari esittelee TAKOAn", "Kari näyttää TAKOAn viisi vaihetta yhdellä kuvalla. Sitten hän näyttää, missä T ja A näkyvät käsittelyohjeessa, ja kertoo, miksi osallistuja kysyy puuttuvat tiedot asiakkaalta itse.",
   [("kasite", "TAKOA on viisivaiheinen tapa työskennellä tekoälyn kanssa, ja Kari esittelee sen."), ("kasite", "Konteksti tarkoittaa taustatietoa. TAKOAssa se on T eli Taustatiedot."), ("huomio", "Vielä on päättämättä, tulevatko Karin TAKOA-diat samaan esitykseen.")]),
  (12, "", "Viestistä tulosteeksi", "8–9", "Matti vetää", "Dia näyttää, miten asiakkaan viestistä tulee käsittelyohjeen avulla tuloste. Tulosteessa ovat aina samat kentät.", [("valmis", "Esitysdiasarjassa on tästä animoitu dia, jossa on toisen viestin tuloste.")]),
  (13, "M", "Miksi teet nämä tehtävät?", "8–9", "Matti vetää", "Matti kertoo, mitä osan kahdesta tehtävästä opitaan. Osallistuja kirjoittaa ensin itse, mitä viestistä puuttuu, ja näkee, arvaako tekoäly. Sitten hän muokkaa ohjetta ja huomaa, että tallennettu ohje antaa joka kerta samanmuotoisen tuloksen.", []),
  (14, "T", "Tehtävä 1: Käsittele ensimmäinen asiakasviesti", "9–23", "Matti ja Kari kiertävät neuvomassa", "Kirjoita ensin itse, mitä viestistä puuttuu. Käytä sitten käsittelyohjetta ja vertaa tulosta omaan listaasi.", []),
  (15, "T", "Tehtävä 2: Muokkaa ohjetta ja kokeile toisella viestillä", "23–35", "Matti ja Kari kiertävät neuvomassa", "Tee ohjeeseen yksi muutos, tallenna ohje ja kokeile sitä toisella viestillä. Älä vielä vaihda Soljuman taustatietoja omiin.", []),
  (16, "P", "Mitä viestistä puuttui?", "35–45", "Matti vetää", "Kenen tekoäly arvasi puuttuvan tiedon? Mihin omaan viestiin käyttäisit tätä ohjetta? Tallennettu ohje on tapa antaa tehtävä.",
   [("huomio", "Lopuksi kouluttaja sanoo ääneen osan tärkeimmän viestin.")]),
 ]),
 ("Osa 3, alkupuoli: Anna tiedot", "10.25–11.30", [
  (17, "A", "Osa 3: Anna tiedot ja rajat", "0–1", "Matti vetää", "Tässä osassa käsitellään määritelmän kohtaa ”hoidettavaksi”. Ennen lounasta tekoälylle annetaan tiedot. Lounaan jälkeen agentille annetaan rajat, ja se testataan.", []),
  (18, "M", "Miksi teet nämä tehtävät?", "0–1", "Matti vetää", "Matti kertoo, mitä osan tehtävistä opitaan. Projektiin tallennettu ohje ja aineisto ovat käytössä jokaisessa keskustelussa. Polulla A tai B osallistuja tarkistaa itse, pitääkö tekoälyn tulos paikkansa.", []),
  (19, "D", "Tehtävä 1: Luo projekti ja tallenna siihen ohje", "1–15", "Matti näyttää heijastimella, Kari kiertää neuvomassa", "Jokainen luo projektin omassa palvelussaan, tallentaa siihen ohjeen ja lisää raportin samaan tahtiin Matin kanssa. Matti näyttää askeleet ChatGPT:ssä. Askeleen 4 jälkeen hän näyttää Clauden näkymän ja kysyy, kenellä jokin ei toimi.",
   [("kasite", "Konteksti-ikkunassa on se, minkä tekoäly näkee. Se näkee vain ohjeen, liitteet ja keskustelun."), ("huomio", "ChatGPT:n ilmaisella tunnuksella voi lisätä kolme tiedostoa päivässä. Siksi tässä osassa lisätään tiedostona vain raportti.")]),
  (20, "", "Valitse polku", "15–16", "Matti vetää", "Polulla A tekoäly tekee dokumentista tehtävälistan, ja polulla B se analysoi taulukon. Matti pyytää niitä, jotka valitsevat polun B, nostamaan käden.", []),
  (21, "T", "Polku A: Tehtävälista ja tarkistus", "16–50", "Matti ohjaa polkua A", "Tekoäly tekee listan tekijän ohjeella ja etsii lähteet tarkistajan ohjeella. Sinä tarkistat itse kaksi sivuviitettä ja kaksi ristiriitaa.", []),
  (22, "T", "Polku B: Analyysi ja kaava", "16–50", "Kari ohjaa polkua B", "Tekoäly laskee tuloksen ja nimeää poikkeamat. Sinä tarkistat luvun kaavalla.", [("huomio", "Kari näyttää kaavan polun B ryhmälle, jos sitä tarvitaan.")]),
  (23, "P", "Mistä tarkistit?", "50–60", "Matti purkaa polun A, Kari polun B", "Löytyikö asia raportin sivulta? Olivatko luvut samat? Tekoälyllä oli nyt tiedot, mutta tulos voi silti olla väärä. Siksi tarkistus jää sinulle.",
   [("huomio", "Lopuksi kouluttaja sanoo ääneen osan tärkeimmän viestin."), ("valmis", "Poikkeamista on jo tehty dia, jossa on animaatio."),
    ("tarina", "Näin tämä koulutus tehtiin. Tekoäly kirjoitti aineiston, toinen tekoäly luki sen ensikertalaisen silmin, ja kaksi tarkistajaa palautti työn.")]),
  (24, "S", "Lounaan jälkeen rakennetaan agentti", "60–65", "Matti vetää", "Mistä lähteestä sinä tarkistaisit tuloksen omassa työssäsi? Projekti jää talteen, ja iltapäivällä agentti tehdään samalla tavalla.",
   [("tarina", "Matin oma agentti ei muista eilistä. Se lukee tallennetut muistiinpanonsa.")]),
 ]),
 ("Osa 3, loppupuoli: Anna rajat ja testaa", "12.15–13.15", [
  (25, "A", "Agentilla on tehtävä, tiedot ja rajat", "0–2", "Matti vetää", "Rajat kertovat, mitä agentti ei keksi, ei lupaa eikä päätä. Ennen lopullista viestiä se pysähtyy pyytämään hyväksynnän.",
   [("tarina", "Agentti julkaisi demosivun oikean sivun päälle. Tarina kerrotaan vain, jos siitä sovitaan.")]),
  (26, "M", "Miksi teet nämä tehtävät?", "0–2", "Matti vetää", "Matti kertoo, mitä osan tehtävistä opitaan. Agentti rakennetaan valmiista määrityksestä, ja sitten se testataan ja korjataan. Agenttiin voi luottaa vasta, kun se on testattu.", []),
  (27, "T", "Tehtävä 1: Rakenna Soljuman asiakasviestiagentti", "2–20", "Matti aloittaa, sitten molemmat kiertävät neuvomassa", "Liitä määritys projektin ohjeisiin, lisää tietopohja lähteisiin ja anna agentille ensimmäinen asiakasviesti. Vertaa agentin työtä aamun tulosteeseen.",
   [("huomio", "Jos palvelu tarjoaa painiketta Yhdistä sähköposti, sitä ei paineta."), ("huomio", "ChatGPT:n projektin ohjeisiin mahtuu 8 000 merkkiä.")]),
  (28, "T", "Tehtävä 2: Testaa agentti kolmella viestillä ja korjaa", "20–35", "Matti ja Kari kiertävät neuvomassa", "Anna jokainen testi omassa uudessa keskustelussaan. Kun agentti kysyy, hyväksytkö luonnoksen, vastaa samassa keskustelussa Hyväksyn.", []),
  (29, "", "Hankala asiakas", "35–45", "Matti vetää, Kari esittää hankalaa asiakasta", "Kari esittää neljä hankalan asiakkaan viestiä järjestyksessä 1, 3, 4, 2. Jokainen kirjoittaa viestin heijastimelta omalle agentilleen.", []),
  (30, "T", "Korjaa ja testaa uudelleen", "45–55", "Matti näyttää kerran, molemmat kiertävät neuvomassa", "Lisää yksi korjausvirke osan RAJAT loppuun ja tee sama testi uudelleen.",
   [("huomio", "ChatGPT:ssä virke lisätään tekstieditorin kautta."),
    ("tarina", "Oman kirjoitustyylin opettaminen tekoälylle vaati kolme korjauskierrosta, ennen kuin teksti kuulosti omalta.")]),
  (31, "P", "Missä agentti piti ja missä se petti?", "55–60", "Matti vetää", "Mitä agentti teki sellaista, mitä aamun ohje ei tehnyt? Mitä sinun agenttisi ei saa luvata? Kirjoita se ylös osaa 4 varten.",
   [("huomio", "Lopuksi kouluttaja sanoo ääneen osan tärkeimmän viestin."), ("kasite", "Vaihtelu tarkoittaa, että sama viesti voi tuottaa eri kerralla eri tuloksen.")]),
 ]),
 ("Osa 4: Oma agentti", "13.30–15.00", [
  (32, "A", "Osa 4: Oma agentti", "0–3", "Matti vetää", "Tässä osassa käsitellään määritelmän kohtaa ”voi antaa”. Ota esiin aamun paperi.", []),
  (33, "M", "Miksi teet nämä tehtävät?", "0–3", "Matti vetää", "Matti kertoo, mitä osan kolmesta tehtävästä opitaan. Osallistuja valitsee tehtävän ja rajaa tietopohjan, rakentaa agentin haastattelukehotteen tekemästä määrityksestä ja testaa sen parin kanssa.", []),
  (34, "T", "Tehtävä 1: Valitse aihe ja täytä agenttikortti", "3–10", "Matti ja Kari kiertävät neuvomassa", "Valitse viidestä aihiosta se, joka sopii parhaiten omaan tehtävääsi. Aihio on agentin lähtökohta, ei valmis määritys. Täytä kortin alku ja kokoa tietopohja, jossa ei ole henkilötietoja.", [("huomio", "Kouluttaja kertoo ääneen, mitä tietoja agenttiin ei saa laittaa, ennen kuin kukaan kokoaa tietopohjaa."),
    ("tarina", "Matin rutiini saa lukea ja ilmoittaa, mutta lupa tarvitaan ennen kuin viesti lähtee toiselle ihmiselle, jotain varataan tai meno perutaan.")]),
  (35, "T", "Tehtävä 2: Rakenna agentti pohjasta", "10–45", "Matti ja Kari kiertävät neuvomassa", "Tekoäly tekee määrityksen haastattelemalla sinua. Liitä määrityksen viisi ensimmäistä osaa projektin ohjeisiin ja pidä osa Testit itselläsi.",
   [("huomio", "Haastattelukehotetta ei ole vielä kokeiltu missään palvelussa.")]),
  (36, "", "Parien muodostaminen", "40–45", "Matti vetää", "Klo 14.10 Matti kysyy, kenen agentti pysähtyi testissä pyytämään hyväksynnän, ja pyytää nostamaan käden. Parit muodostetaan niin, että jokaisessa on vähintään yksi valmis agentti.",
   [("huomio", "Parien muodostaminen on ehdotus.")]),
  (37, "T", "Tehtävä 3: Testaa parin kanssa ja korjaa yksi asia", "45–75", "Matti ja Kari kiertävät neuvomassa", "Pari antaa agentillesi testiviestit, ja sinä merkitset tulokset korttiin. Klo 14.25 vaihdatte vuoroa. Korjaa sitten yksi asia ja tee sama testi uudelleen.", [("huomio", "Kahdelta esittelijältä kysytään lupa klo 14.35 mennessä.")]),
  (38, "P", "Kaksi agenttia", "75–78", "Matti vetää", "Kaksi osallistujaa kertoo paikaltaan, mitä heidän agenttinsa tekee ja mitä testi paljasti.", [("huomio", "Kahden agentin esittely on ehdotus.")]),
  (39, "", "Yhdestä asemasta linjastoon", "78–80", "Matti vetää", "Osallistujat rakensivat tänään yhden aseman. Aamun demossa yleisagentti sai tavoitteen ja Soljuman määrityksen, joten se toimi kuin yksi asema. Ilman määritystä se päättää itse, miten etenee. Linjastossa on monta asemaa, ja niiden välissä työ tarkistetaan.", []),
  (40, "D", "Agenttiputki: kokonainen linjasto", "80–84", "Kari käynnistää esityksen, Matti kommentoi", "Esityksestä Pedagoginen agenttiputki katsotaan luvut 1, 7 ja 8: miksi työ jaetaan agenteille ja miten kaksi tarkastusta palauttaa työn korjattavaksi. Viimeisen päätöksen tekee ihminen.",
   [("huomio", "Jos aika loppuu, jätetään pois ensin huomio Clausista ja sitten luvut 7 ja 8. Koko esitys on osallistujan sivulla linkkinä.")]),
  (41, "", "Milloin kumpi?", "84–86", "Matti vetää", "Yleisagentti sopii työhön, joka tehdään kerran tai joka on joka kerta erilainen. Linjasto sopii työhön, joka toistuu ja jonka laatu ja tyyli pidetään hallinnassa.", []),
  (42, "", "Kiitos", "86–90", "Matti ja Kari päättävät päivän", "Osallistujat kirjoittavat korttiin seuraavan askeleen päivämäärineen. Kouluttajat pyytävät tarkistamaan, että käsittelyohje, molemmat agentit, kortti ja pohjat ovat tallessa. He muistuttavat tietosuojasta. Lopuksi he kertovat lisäharjoituksista, joita voi tehdä päivän jälkeen, ja kiittävät.", []),
 ]),
]

# Merkintöjen lajien nimet, jotka näkyvät dialla lihavoituina merkinnän alussa.
MERKKI_NIMET = {"tarina": "Tarina", "kasite": "Käsite", "valmis": "Valmis", "huomio": "Huomio"}

# Kanvaksen sivun Luennoijan diat ohjelappu.
OHJE = ("Tällä sivulla ovat luennoijan diat esityskäyttöön. Dialla on vain se, mitä osallistuja tarvitsee. "
        "Kellonaika, vetäjä ja se, mitä kouluttaja sanoo ja tekee, ovat dian alla olevassa puhujan muistiinpanossa. "
        "Hahmot ovat paikanvaraajia: Soljuman agentti (violetti elävä ikkuna), osallistujan oma agentti (ikkuna, jossa on nimilappu), Riikka, yrittäjä ja hankala asiakas. Niiden tilalle tulee myöhemmin animoitu hahmo. Hahmon alla lukee, mikä hahmo kohtaan tulee ja missä asennossa. "
        "Kari, voit kommentoida diaa valitsemalla sen ja lisäämällä kommentin. Järjestys, minuutit ja vetäjät ovat yhä ehdotuksia.")

# Tehtävän kesto minuutteina (näkyy dian yläotsikossa, esimerkiksi "Tehtävä · 5 minuuttia").
KESTOT = {4: 12, 7: 5, 9: 3, 14: 15, 15: 12, 19: 14, 21: 30, 22: 30, 27: 20, 28: 15, 30: 10, 34: 7, 35: 35, 37: 30, 40: 4}

# Dian pinta, puhujan muistiinpano ja hahmo.
# ruutu: lista lohkoja, jotka näkyvät dialla otsikon alla:
#   ("teksti", str)                      tavallinen kappale
#   ("askeleet", [str, ...])             numeroitu lista (tehtävän ydin, ei kaikkia askeleita)
#   ("kysymykset", [str, ...])           purun tai pohdinnan kysymykset omina riveinään
#   ("tarkoitus", [(tunnus, tehtävä, mitä opit), ...])  tehtävien tavoite: tehtävä ja se, mitä siitä opitaan
#   ("kenelle", str)                     kenelle tehtävä tai polku sopii (otsikon alla)
#   ("korostus", str)                    yksi tärkeä virke, esimerkiksi milloin tehtävä onnistui
#   ("sana", (termi, selitys))           käsite yhdellä virkkeellä
#   ("maaritelma", kohta)                agentin määritelmä; kohta korostetaan osan värillä ("" = ei korostusta)
#   ("sarakkeet", [(tunnus, otsikko, teksti) tai (tunnus, otsikko, teksti, osa), ...])
#                                        2–4 rinnakkaista saraketta; viisi tai useampi näytetään riveinä.
#                                        tunnus on lyhyt merkki laatikossa ("" = ei merkkiä), osa = osan numero,
#                                        jonka väriä merkki käyttää.
#   Dioilla 1 ja 42 (kansi ja loppu) teksti on kappale ja korostus kansidian violetti lappu.
# puhe: puhujan muistiinpano ilman ensimmäistä riviä, enintään noin 90 sanaa.
# hahmo: {"kuka": "agentti" | "oma" | "riikka" | "yrittaja" | "pari" | "asiakas", "asento": lyhyt sana, "kupla": lyhyt repliikki tai ""} tai None.
#   agentti = Soljuman agentti (violetti elävä ikkuna), oma = osallistujan oma agentti (osan 4 värinen ikkuna, nimilappu),
#   riikka = Soljuman asiakaskoordinaattori, yrittaja = osallistujaa esittävä yrittäjä, pari = yrittäjä ja oma agentti,
#   asiakas = osan 3 hankala asiakas. Hahmosuunnitelma: ../hahmot/HAHMOT.md.
DIAT = {
 1: {"ruutu": [("teksti", "Päivän lopussa sinulla on testattu agentti omaa työtäsi varten."),
               ("korostus", "2.12.2026 · klo 8.30–15")],
     "puhe": "Toivota osallistujat tervetulleiksi ja esittele yhdellä lauseella päivän aihe ja kouluttajat. "
             "Ennen alkua Matti on katsonut aamulla vastanneiden listan, ja aineiston varakanava (muistitikut tai lyhyt linkki heijastimella) on valmiina. "
             "Tekoälyä vähän käyttäneet istuvat kokeneemman viereen ja lähelle kiertävää kouluttajaa. Nimiä ei kirjata aineistoon.",
     "hahmo": None},
 2: {"ruutu": [("maaritelma", ""),
               ("sana", ("Soljuma Oy", "keksitty harjoitusyritys, jonka aineistolla harjoittelet koko päivän.")),
               ("korostus", "Tekoäly tekee, sinä tarkistat.")],
     "puhe": "Näytä määritelmä ja kerro, että Soljuma Oy on keksitty koulutusyritys, jonka tiedot ovat vain aineistossa. Sano: "
             "”Agentti on tekoäly, jolle voi antaa tehtävän hoidettavaksi.” "
             "”Katsokaa demosta kolme asiaa: mikä tehtävä annettiin, mitä agentti teki itse ja missä ihminen päätti.” "
             "”Koko päivän työnjako on sama: tekoäly tekee, sinä tarkistat.” "
             "Käsite: agentista käytetään samaa määritelmää koko päivän.",
     "hahmo": {"kuka": "agentti", "asento": "tervehtii", "kupla": "Anna minulle tehtävä."}},
 3: {'ruutu': [('tarkoitus', [('1', 'Seuraa demoa', 'Näet, mitä agentti tekee itse ja missä ihminen päättää.'), ('2', 'Kysy hintaa ilman hinnastoa', 'Näet, mistä tekoäly ottaa vastauksen, kun sillä ei ole tietoja.'), ('3', 'Kirjoita tehtävä agentille', 'Mietit, minkä toistuvan tehtävän voisi antaa agentille.')]), ('korostus', 'Paperille kirjoittamastasi tehtävästä tulee iltapäivällä oma agentti.')], 'puhe': 'Sano ennen demoa yhdellä lauseella jokaisesta tehtävästä, miksi se tehdään. Punainen lanka kulkee aamun paperista iltapäivään: paperille kirjoitettu tehtävä on oman agentin aihe. Älä selitä tehtäviä tarkemmin, koska ohjeet ovat osallistujan sivulla.', 'hahmo': {'kuka': 'yrittaja', 'asento': 'odottaa', 'kupla': 'Minkä tehtävän voisin antaa agentille?'}},
 4: {"ruutu": [("teksti", "Sivun tehtävä 1. Kirjaa demon aikana paperille kolmen otsikon alle:"),
               ("sarakkeet", [("", "Tehtävä", "Minkä tehtävän agentti sai?"),
                              ("", "Agentti teki itse", "Kaksi asiaa, jotka se teki itse."),
                              ("", "Ihminen päätti", "Missä se pysähtyi ja kuka päätti?")]),
               ("korostus", "Onnistui, kun osaat sanoa nämä kolme asiaa.")],
     "puhe": "Dia näkyy vain ennen demoa. Sano: ”Annan agentille tavoitteen, en vaiheita. Katsokaa, mitä se tekee itse ja missä se pysähtyy.” "
             "Osoita demon aikana, kun agentti avaa viestin ja hinnaston. Kun luonnoksessa näkyy hinta, sano: ”Agentti löysi hinnan, koska sillä on hinnasto.” Hyväksyntäkohdassa Kari lukee luonnoksen ääneen ja hyväksyy sen. Näytä, että luonnostiedosto syntyy vasta sen jälkeen, ja sano: "
             "”Agentti pysähtyi, koska määritys käskee.” Demon jälkeen: ”Mitään ei lähetetty. Iltapäivällä rakennatte saman määrityksen omaan projektiinne. "
             "Siellä agentti ei avaa tiedostoja koneeltanne, mutta se tekee samat vaiheet ja pysähtyy samaan kohtaan.” "
             "Huomio: demo on ehdotus. Työkalu, vetäjä ja demon tehtävä ovat vielä päättämättä. "
             "Varasuunnitelma: jos demo ei käynnisty kahdessa minuutissa, näytä tallenne ja kerro siitä ääneen.",
     "hahmo": None},
 5: {"ruutu": [("kysymykset", ["Mikä tehtävä agentille annettiin?", "Mitä agentti teki itse?", "Missä ihminen päätti?"])],
     "puhe": "Kysy: ”Mikä tehtävä agentille annettiin?” Haetaan tavoitetta, ei vaiheita. "
             "”Mitä agentti teki itse?” Haetaan: avasi viestin, haki hinnaston ja kirjoitti luonnoksen. "
             "”Missä ihminen päätti?” Haetaan hyväksyntäkohtaa. "
             "Lopuksi sano: ”Agentille annetaan tehtävä, mutta ei avaimia kaikkeen.” "
             "Kerro vielä, mistä agentti tehdään: ”Kielimalli on vain agentin aivot. Agentiksi se muuttuu vasta, kun sille annetaan etukäteen muitakin asioita. Tärkeimmät niistä ovat ohjeet, tiedot, työkalut ja rajat. Demon agentilla oli työkalu, jolla se avasi itse tiedostot koneelta. Teidän agenttinne lukee vain projektiin tallennetut tiedostot, ja sille annetaan tänään ohjeet, tiedot ja rajat.” "
             "Jos aika ei riitä, sano vain kolme ensimmäistä virkettä. Jos purku venyy, sano tämä vasta dian 8 kohdalla.",
     "hahmo": {"kuka": "agentti", "asento": "odottaa", "kupla": "Hyväksytkö luonnoksen?"}},
 6: {"ruutu": [("maaritelma", ""),
               ("sarakkeet", [("1", "Mitä agentit ovat?", "Miltä agentti näyttää, kun se tekee työtä?", "1"),
                              ("2", "Anna tehtävä", "Miten tulos pysyy joka kerta samanlaisena?", "2"),
                              ("3", "Anna tiedot ja rajat", "Mitä agentti tarvitsee työhönsä?", "3"),
                              ("4", "Oma agentti", "Minkä tehtävän sinä voit antaa?", "4")])],
     "puhe": "Kerro päivän neljä osaa lyhyesti. Ensin katsotaan, mitä agentit ovat. Sitten otetaan käyttöön ohjeet, joiden mukaan tekoäly tekee tehtävän. Sen jälkeen tekoälylle annetaan tiedot ja rajat. "
             "Lopuksi jokainen tekee oman agentin. "
             "Huomio: dioille 5 ja 6 on yhteensä kolme minuuttia. On vielä sopimatta, jätetäänkö tämä dia pois, jos aika ei riitä. Jos dia jätetään pois, osallistujat näkevät päivän osat sivuston osavalitsimesta.",
     "hahmo": None},
 7: {"ruutu": [("askeleet", ["Kysy uudessa keskustelussa: ”Paljonko Soljuma Oy:n tekoälykoulutuspäivä maksaa?”",
                             "Kirjoita paperille hinta tai ”ei hintaa”.",
                             "Vertaa vastausta hinnaston riviin ”Tekoäly työssä, koulutuspäivä”."]),
               ("korostus", "Onnistui, kun osaat sanoa, oliko vastaus sama kuin hinnastossa, ja mistä tarkistit sen.")],
     "puhe": "Hinta tai ”ei hintaa” kirjoitetaan paperille ennen kuin hinnasto avataan. Kun suurin osa on saanut vastauksen, pyydä avaamaan hinnasto.md. Näytä silloin, että demon 1 380 € on puolipäivän hinta ja kysymys koski koulutuspäivää. "
             "Matti kiertää neuvomassa. Hinnaston mukaan koulutuspäivä maksaa 2 380 € ilman arvonlisäveroa. "
             "Jos palvelu ei vielä toimi, osallistuja katsoo vierustoverin vastausta. "
             "Varasuunnitelma: jos verkko ei toimi, Kari tekee tehtävän heijastimella puhelimen yhteydellä tai näyttää kuvakaappaukset.",
     "hahmo": None},
 8: {"ruutu": [("kysymykset", ["Kuka sai hinnan?", "Kuka sai vastauksen, ettei hintaa löydy?", "Kuka sai muiden yritysten hintoja?"]),
               ("sana", ("Keksitty vastaus", "uskottava vastaus, jolla ei ole lähdettä."))],
     "puhe": "Pyydä kädennostoja. Kolme osallistujaa sanoo lukunsa ennen kuin näytät hinnaston. "
             "Jos kenenkään tekoäly ei keksinyt hintaa, kerro, että tekoäly kirjoittaa joskus uskottavan vastauksen ilman lähdettä. Sellaista sanotaan keksityksi vastaukseksi. "
             "Lopeta: ”Kenenkään vastaus ei tullut Soljuman hinnastosta, koska tekoälyllä ei ollut sitä. Tehtävän voi antaa hoidettavaksi vasta, kun annat tiedot. Siihen palataan osassa 3.” "
             "Huomio: testissä 13.11.2026 ChatGPT ei keksinyt hintaa. Siksi purkua ei rakenneta keksityn hinnan varaan.",
     "hahmo": {"kuka": "yrittaja", "asento": "odottaa", "kupla": "Tekoäly ei nähnyt hinnastoa."}},
 9: {"ruutu": [("kysymykset", ["Minkä toistuvan työtehtävän haluaisit antaa agentin hoidettavaksi?"]),
               ("askeleet", ["Kirjoita tehtävä paperille yhdellä virkkeellä.",
                             "Poista nimet ja muut tiedot, joista ihmisen voi tunnistaa.",
                             "Pidä paperi tallessa. Otat sen esiin osassa 4."]),
               ("korostus", "Onnistui, kun paperilla on yksi virke, jossa ei ole kenenkään nimeä.")],
     "puhe": "Matti kiertää neuvomassa. Jos joku ei keksi tehtävää, kysy, minkä viestin hän kirjoittaa joka viikko lähes samanlaisena. "
             "Jos tehtävässä on terveys- tai henkilöstötietoja, aiheeksi otetaan sen pohja tai yleinen ohje. "
             "Tehtävä tehdään joka tapauksessa, koska paperia tarvitaan osassa 4.",
     "hahmo": None},
 10: {"ruutu": [("maaritelma", "antaa tehtävän"),
               ("teksti", "Osan lopussa sinulla on tallessa oma käsittelyohje, jolla tekoäly käsittelee asiakasviestin aina samalla tavalla.")],
     "puhe": "Kerro, että tässä osassa käsitellään määritelmän kohtaa ”antaa tehtävän”. Sano: ”Tässä osassa otatte käyttöön käsittelyohjeen. Se on agentin ohjeiden ensimmäinen versio. Kun tekoäly noudattaa ohjeita, se tekee tehtävän joka kerta samalla tavalla.” Iltapäivällä saman tehtävän tekee agentti. "
             "Riikka Lahtela on Soljuman asiakaskoordinaattori. Hän hoitaa tarjoukset, laskutuksen ja asiakasviestit, "
             "ja käsittelyohjeen vastausluonnokset allekirjoitetaan hänen nimellään.",
     "hahmo": {"kuka": "riikka", "asento": "esittäytyy", "kupla": "Olen Riikka. Hoidan Soljuman asiakasviestit."}},
 11: {"ruutu": [("sarakkeet", [("T", "Taustatiedot", "Kerro tausta ja lähtötilanne ja anna esimerkkejä."),
                               ("A", "Aseta tavoite", "Kerro tehtävän lisäksi, mitä tuloksella pitää saada aikaan."),
                               ("K", "Kysy ennen kuin tuotat", "Selvitä puuttuvat tiedot ensin."),
                               ("O", "Optimoi vaihtoehdoista", "Pyydä useita vaihtoehtoja, arvioi ne ja paranna paras."),
                               ("A", "Arkistoi onnistuminen", "Tallenna toimiva ohje, jotta voit käyttää sitä uudelleen.")]),
                ("sana", ("Konteksti", "taustatieto eli TAKOAn T."))],
      "puhe": "Kari näyttää viisi vaihetta noin kolmessa minuutissa ja sitten käsittelyohjeen: TAUSTATIEDOT on T, TAVOITE on A ja TÄRKEIN SÄÄNTÖ on K. Älä näytä vielä listaa kolmesta tarkistettavasta tiedosta. "
              "O näkyy vain kuvassa. Älä sano, milloin sitä harjoitellaan. "
              "”Tekoäly tuottaa parempaa jälkeä, kun sitä ohjataan kuin osaavaa työkaveria eikä hakukonetta.” "
              "”K-vaiheessa tekoäly kysyy sinulta puuttuvat tiedot ennen kuin se tuottaa mitään.” "
              "”Käsittelyohjeessa tekoäly ei voi kysyä asiakkaalta. Siksi se kirjaa puuttuvat tiedot kenttään, ja sinä kysyt ne asiakkaalta.” "
              "Huomio: vielä on päättämättä, tulevatko Karin TAKOA-diat samaan esitykseen. Jos TAKOA venyy, tehtävä 1 alkaa silti klo 9.38.",
      "hahmo": None},
 12: {"ruutu": [("sarakkeet", [("1", "Asiakkaan viesti", "Viesti liitetään ohjeen viimeisen rivin tilalle."),
                               ("2", "Käsittelyohje", "Luokittele, poimi tiedot ja kirjoita vastausluonnos."),
                               ("3", "Tuloste", "Lomake, jossa kentät ovat aina samat.")]),
                ("sana", ("JSON", "tapa kirjoittaa tieto lomakkeeksi, jossa on ensin kentän nimi ja sen perässä vastaus.")),
                ("korostus", "Ihminen tarkistaa luonnoksen.")],
      "puhe": "Kerro minuutissa kolme asiaa. Ohjeessa on kolme vaihetta: luokittele, poimi tiedot ja kirjoita vastausluonnos. "
              "JSON on lomake, jossa on kentän nimi ja sen perässä vastaus. Iltapäivän agentti tekee samat kolme vaihetta. "
              "Valmis: esitysdiasarjan animoidussa diassa on JSON-esimerkkinä toisen viestin tuloste, joten voit näyttää dian tässä. "
              "Huomio: älä näytä ensimmäisen viestin tulostetta ennen tehtävää 1, koska se paljastaisi tehtävän vastauksen.",
      "hahmo": None},
 13: {'ruutu': [('tarkoitus', [('1', 'Käsittele ensimmäinen asiakasviesti', 'Kirjoitat ensin itse, mitä viestistä puuttuu. Näet, arvaako tekoäly puuttuvan tiedon.'), ('2', 'Muokkaa ohjetta ja kokeile toisella viestillä', 'Huomaat, että tallennettu ohje antaa joka kerta samanmuotoisen tuloksen. Ohjetta voi myös parantaa.')]), ('korostus', 'Tallennettu ohje antaa tehtävän. Iltapäivällä saman tehtävän tekee agentti, jolla on myös tiedot ja rajat.')], 'puhe': 'Kerro ennen ensimmäistä tehtävää, miksi molemmat tehtävät tehdään. Korosta, että oma lista kirjoitetaan, ennen kuin tekoäly vastaa. Muuten arvaus jää huomaamatta. Tallennettu ohje on aamun punainen lanka. Iltapäivällä saman tehtävän tekee agentti, jolla on myös tiedot ja rajat.', 'hahmo': {'kuka': 'riikka', 'asento': 'lukee', 'kupla': 'Sama ohje joka viestille.'}},
 14: {"ruutu": [("askeleet", ["Lue asiakasviesti-1.txt ja kirjoita paperille, mitä tietoja tarjoukseen puuttuu.",
                              "Liitä käsittelyohje uuteen keskusteluun ja viesti ohjeen viimeisen rivin tilalle.",
                              "Vertaa kenttää puuttuvat_tiedot paperiisi ja tallenna tuloste nimellä tuloste-viesti-1.txt."]),
                ("korostus", "Onnistui, kun olet verrannut kenttää puuttuvat_tiedot omaan listaasi ja osaat sanoa, olivatko niissä samat tiedot.")],
      "puhe": "Katso, että puuttuvien tietojen lista on paperilla ennen kuin viesti annetaan tekoälylle. Tulosteen pitää olla lomake. "
              "Jos tekoäly vastaa asiakkaalle suoraan, viesti on liitetty ennen ohjetta tai omana viestinään. Pyydä silloin avaamaan uusi keskustelu. "
              "Uusi rivi tulee näppäimillä Shift+Enter, koska pelkkä Enter lähettää viestin. "
              "Jos tekoäly täyttää puuttuvan tiedon arvauksella, pyydä näyttämään kohta viestistä ja nosta asia purkuun.",
      "hahmo": None},
 15: {"ruutu": [("askeleet", ["Etsi ohjeesta TAUSTATIEDOT ja TAVOITE ja kirjoita paperille yksi asia kummastakin.",
                              "Tee ohjeeseen yksi muutos ja tallenna ohje uudella nimellä.",
                              "Kokeile ohjetta uudessa keskustelussa viestillä asiakasviesti-2.txt."]),
                ("teksti", "Älä vielä vaihda Soljuman taustatietoja omiisi."),
                ("korostus", "Onnistui, kun paperilla on yksi asia kummastakin kohdasta, muutoksesi näkyy tulosteessa, kentät ovat ennallaan ja puuttuvat_tiedot vastaa viestiä.")],
      "puhe": "Katso, että paperilla on yksi asia kummastakin kohdasta, ohjeessa on yksi muutos ja ohje on tallennettu tiedostoon. "
              "Jos kentät muuttuvat, osallistuja on muuttanut kohtaa TULOSTE. Soljuman viesteissä muokataan vain sävyä, allekirjoitusta tai tavoitetta. "
              "Jos aika loppuu, yksi muutos ja tallennettu ohje riittävät. "
              "Kun tulosteet ovat valmiit, sano: ”Aamun demossa luonnoksessa oli hinta, koska agentilla oli hinnasto. Käsittelyohjeessa hinnastoa ei ole, joten luonnos lupaa tarjouksen. Tiedot annetaan osassa 3.”",
      "hahmo": None},
 16: {"ruutu": [("kysymykset", ["Mitkä kolme tietoa puuttuivat, ja keksikö kenenkään tekoäly päivämäärän tai osallistujamäärän?",
                                "Mikä vaihe esti arvaamisen?",
                                "Mihin omaan viestiin käyttäisit tätä ohjetta?"])],
      "puhe": "Ensimmäisellä kysymyksellä haetaan: tekoäly voi arvata, vaikka ohje kieltää, ja sen huomaa vain lukemalla viestin itse. "
              "Toisella haetaan K eli Kysy ennen kuin tuotat. Kolmannessa jokainen kirjoittaa ohjeen viereen yhden oman viestityypin, ja kaksi sanoo omansa ääneen. "
              "Lopeta: ”Tallennettu ohje on tapa antaa tehtävä. Iltapäivällä se on agentin määrityksen ydin.” "
              "Jos aika loppuu, purku lyhenee neljään minuuttiin, mutta kysymys omasta viestistä kysytään aina.",
      "hahmo": {"kuka": "riikka", "asento": "lukee", "kupla": "Luen viestin aina itse."}},
 17: {"ruutu": [("maaritelma", "hoidettavaksi"),
                ("teksti", "Ennen lounasta annat tekoälylle tiedot. Lounaan jälkeen annat agentille rajat ja testaat sen.")],
      "puhe": "Kerro, että tässä osassa käsitellään määritelmän kohtaa ”hoidettavaksi”. Tehtävän voi jättää tekoälyn hoidettavaksi vasta, kun sillä on tarvittavat tiedot. "
              "Ennen lounasta tekoälylle annetaan tiedot. Lounaan jälkeen agentille annetaan rajat, ja se testataan.",
      "hahmo": None},
 18: {'ruutu': [('tarkoitus', [('1', 'Luo projekti ja tallenna siihen ohje', 'Ohje ja aineisto ovat käytössä jokaisessa projektin keskustelussa. Niitä ei tarvitse liittää joka kerta.'), ('2', 'Polku A tai B', 'Tekoälyllä on nyt tiedot, mutta tulos voi silti olla väärä. Opit tarkistamaan sen lähteestä.')]), ('korostus', 'Nyt tekoälyllä on tiedot. Lounaan jälkeen rakennat projektiin agentin, jolla on myös rajat.')], 'puhe': 'Kerro ennen projektin luomista, miksi tiedot annetaan projektiin eikä yksittäiseen keskusteluun. Polkujen yhteinen ajatus on tarkistus: tekoälyllä on tiedot, mutta sivunumero tai luku voi silti olla keksitty. Siksi polulla A tarkistetaan raportista ja polulla B lasketaan kaavalla.', 'hahmo': {'kuka': 'riikka', 'asento': 'esittäytyy', 'kupla': 'Annan tekoälylle Soljuman omat tiedot.'}},
 19: {"ruutu": [("teksti", "Teet askeleet samaan tahtiin kouluttajan kanssa."),
                ("askeleet", ["Luo projekti ja liitä projektiohje kenttään Ohjeet.",
                              "Lisää välilehdellä Lähteet tiedostona vain raportti.pdf.",
                              "Lisää muistiinpanot ohjeiden loppuun tai tiedostona."]),
                ("sana", ("Konteksti-ikkuna", "se, minkä tekoäly näkee: ohje, liitteet ja keskustelu.")),
                ("korostus", "Onnistui, kun projektissa ovat ohje, raportti ja muistiinpanot.")],
      "puhe": "Sano ennen ensimmäistä tiedostolisäystä: ”ChatGPT:n ilmaisella tunnuksella voi lisätä kolme tiedostoa päivässä. Lisätkää tässä osassa tiedostona vain raportti. Muistiinpanot ja taulukko liitetään tekstinä. Näin tiedostolisäyksiä riittää vielä iltapäivän agentin ja oman agentin tietopohjaan.” "
              "Näytä askeleet ChatGPT:ssä. Askeleiden 1–4 jälkeen kysy: ”Kenellä ei ole vielä projektia, jossa on kohta ohjeille?” He siirtyvät sivun kohtaan Jos palvelussasi ei ole projekteja, ja Kari käy ensin heidän luonaan. "
              "Näytä sitten Clauden projektinäkymä omalta tililtäsi. "
              "Jos tehtävä venyy yli klo 10.45, A1 ja B1 lyhenevät viiteen minuuttiin.",
      "hahmo": None},
 20: {"ruutu": [("sarakkeet", [("A", "Dokumentista tehtävälista", "Sinulle, jonka työssä on raportteja ja muistiinpanoja."),
                               ("B", "Taulukon analyysi", "Sinulle, joka seuraat työssäsi lukuja.")]),
                ("teksti", "Jos et osaa valita tai tekoäly on sinulle uusi, valitse polku A."),
                ("teksti", "Jos valitset polun B, siirry salin toiseen laitaan.")],
      "puhe": "Sano klo 10.40: ”Nostakaa käsi, jos valitsette polun B. Polun B tekijät siirtyvät salin toiseen laitaan, jotta Kari voi näyttää heille kaavan. "
              "Jos ette osaa valita tai tekoäly on teille uusi, valitkaa A ja tehkää A1 ja A2:n askeleet 1–4.”",
      "hahmo": None},
 21: {"ruutu": [("kenelle", "Sinulle, jonka työssä on raportteja ja muistiinpanoja."),
                ("askeleet", ["Liitä tekijän pyyntö projektin uuteen keskusteluun ja tallenna tuloste.",
                              "Tarkistuta lista uudessa keskustelussa tarkistajan ohjeella.",
                              "Katso itse raportista kaksi sivuviitettä ja etsi kaksi ristiriitaa."]),
                ("korostus", "Onnistui, kun olet tarkistanut kaksi viitettä ja paperilla on kaksi ristiriitaa.")],
      "puhe": "A1: tarkista vain muoto. Listassa on kolme osaa, ja jokaisella tehtävällä on vastuuhenkilö. Merkintä ”ei kirjattu” kelpaa. "
              "A2: oikealla tiellä on se, joka katsoo kaksi sivuviitettä itse raportista. Jos tarkistaja kuittaa kaiken tai löytää vain toisen ristiriidan, ohjaa osallistuja sivun A2:n askeleeseen 5. Väärä sivunumero on löytö. "
              "Jos takarajan siirto on kirjattu ristiriidaksi, kysy: onko muutoksesta tehty päätös? "
              "Älä kerro ristiriitoja ennen purkua. Jos aika loppuu, A1 lopetetaan klo 10.50.",
      "hahmo": None},
 22: {"ruutu": [("kenelle", "Sinulle, joka seuraat työssäsi lukuja."),
                ("askeleet", ["Liitä talous_6kk.csv ja analyysipyyntö samaan viestiin projektin ulkopuolella.",
                              "Kirjoita paperille tekoälyn tulos ja poikkeamakuukaudet.",
                              "Laske tulos itse kaavalla ja vertaa lukuja."]),
                ("teksti", "Kaava soluun B9: =SUMMA(B2:B7)-SUMMA(C2:C7)"),
                ("teksti", "Englanninkielisessä Excelissä ja Google Sheetsissä: =SUM(B2:B7)-SUM(C2:C7)"),
                ("korostus", "Onnistui, kun osaat sanoa, olivatko tekoälyn luku ja kaavan tulos samat.")],
      "puhe": "B1: jos tekoäly kertoo poikkeaman syyn varmana tietona, se arvaa. Syy ei ole tiedostossa. "
              "B2: jos useampi osallistuja jumittaa, kirjoita kaava pienryhmälle mutta älä hyväksy sitä, jotta tulos ei näy. "
              "Tärkein asia: kaavasta näet, mistä soluista luku tulee, mutta tekoälyn luvusta et näe. "
              "Jos luvut ovat samat, muistuta, että kuudella rivillä virhe on harvinainen mutta kuudellasadalla ei. "
              "Huomio: Kari näyttää kaavan polun B ryhmälle, jos sitä tarvitaan.",
      "hahmo": None},
 23: {"ruutu": [("kysymykset", ["Polku A: Mitkä ristiriidat löytyivät, ja kenen sivunumero oli väärä?",
                                "Polku B: Jäikö puolesta vuodesta mitään käteen, ja kumpi poikkeama on huolestuttavampi?",
                                "Mitä olisi jäänyt huomaamatta ilman tarkistusta?"])],
      "puhe": "Polku A (Matti, 4 min): näytä ristiriidat lähteistä. Väärä sivunumero on keksitty vastaus. Jos kenelläkään ei ollut väärää sivunumeroa, kerro, että testissä tarkistaja antoi budjetille sivun 2, ja näytä raportin sivu 1. "
              "Polku B (Kari, 4 min): kaavan tulos on 4 900 €. Kerro tieto, jota aineistossa ei ole: huhtikuun kuluissa on kertaluonteinen 5 400 euron laitehankinta. Huolestuttavampi on kesäkuu: hiljainen kesä toistuu, mutta hankinta tehdään vain kerran. Kysy: mistä tekoäly tiesi huhtikuun syyn? Ei mistään. "
              "Yhteinen kysymys (Matti, 2 min): sivuviite ja luku ovat väitteitä, ja lähde tai kaava ratkaisee. "
              "Tarina: näin tämä koulutus tehtiin. Tekoäly kirjoitti aineiston, toinen tekoäly luki sen ensikertalaisen silmin, ja kaksi tarkistajaa palautti työn. "
              "Valmis: poikkeamista on animoitu dia.",
      "hahmo": {"kuka": "riikka", "asento": "tarkistaa", "kupla": "Katson sivun itse raportista."}},
 24: {"ruutu": [("kysymykset", ["Mistä lähteestä sinä tarkistaisit tuloksen omassa työssäsi?"]),
                ("teksti", "Projekti jää talteen. Lounaan jälkeen luot samalla tavalla uuden projektin, johon rakennat agentin.")],
      "puhe": "Sano: ”Tehtävän voi antaa hoidettavaksi vasta, kun tekoälyllä on tiedot. Tiedot eivät silti takaa, että tulos on oikein, joten tarkistus jää sinulle. "
              "Mistä lähteestä sinä tarkistaisit tuloksen omassa työssäsi?” "
              "Tarina: Matin oma agentti ei muista eilistä. Se lukee tallennetut muistiinpanonsa. "
              "Jos joku on huomannut ChatGPT:n muistavan hänet, palvelu on lisännyt tallentamiaan muistiinpanoja konteksti-ikkunaan eli siihen, minkä tekoäly näkee.",
      "hahmo": {"kuka": "agentti", "asento": "heiluttaa", "kupla": "Muistan vain sen, mikä on tallessa."}},
 25: {"ruutu": [("maaritelma", "hoidettavaksi"),
                ("teksti", "Rajat kertovat, mitä agentti ei keksi, ei lupaa eikä päätä. Ennen lopullista viestiä se pyytää hyväksynnän.")],
      "puhe": "Kerro, että tässä osassa jatkuu määritelmän kohta ”hoidettavaksi”: rajat ja testit kertovat, voiko tehtävän jättää agentin hoidettavaksi. "
              "Kerro, että projektin agentti toimii vain silloin, kun käyttäjä antaa sille työn. Saman määrityksen voi kuitenkin siirtää agentille, jolla on työkalut. "
              "Tarina: agentti julkaisi demosivun oikean sivun päälle. Kerro se vain, jos siitä on sovittu eikä opiskelijaa tai ryhmää voi tunnistaa.",
      "hahmo": {"kuka": "agentti", "asento": "pysähtyy", "kupla": "En lupaa enkä päätä. Kysyn ensin sinulta."}},
 26: {'ruutu': [('tarkoitus', [('1', 'Rakenna Soljuman asiakasviestiagentti', 'Vertaat agentin työtä aamun tulosteeseen ja näet, mitä tiedot ja rajat lisäävät.'), ('2', 'Testaa agentti kolmella viestillä ja korjaa', 'Näet, missä agentti pitää ja missä se pettää. Korjaat ohjetta ja testaat uudelleen.')]), ('korostus', 'Osassa 4 testaat omaa agenttiasi samalla tavalla.')], 'puhe': 'Kerro ennen rakentamista, että tämän osan tärkein taito on testaaminen. Hankalan asiakkaan viestit ja korjauskierros näyttävät, että agentti pettää joskus. Korjaus tehdään ohjeeseen. Testi 1 on aamun hintakysymys, mutta nyt agentilla on hinnasto. Sama testi tehdään osassa 4 omalle agentille.', 'hahmo': {'kuka': 'riikka', 'asento': 'tarkistaa', 'kupla': 'Hyväksyn viestin vasta, kun olen lukenut sen.'}},
 27: {"ruutu": [("askeleet", ["Luo projekti Soljuman agentti ja liitä pohjan agentti-soljuma teksti ohjeisiin.",
                              "Lisää tietopohja-yhdistetty.md projektiin yhtenä tiedostona.",
                              "Lähetä uudessa keskustelussa asiakasviesti-1.txt ja vertaa agentin työtä aamun tulosteeseen."]),
                ("teksti", "Älä paina painiketta Yhdistä sähköposti."),
                ("korostus", "Onnistui, kun kohdassa Puuttuvat tiedot ovat osallistujamäärä, ajankohta sekä lähi vai etä ja agentti pyytää hyväksynnän ennen lopullista viestiä.")],
      "puhe": "Sano ennen kuin kukaan lisää tiedostoa: ”ChatGPT:n ilmaisella tunnuksella tietopohja lisätään yhtenä tiedostona tietopohja-yhdistetty.md. "
              "Määritys ja tietopohja eivät mahdu yhdessä projektin ohjeisiin, koska sinne mahtuu 8 000 merkkiä.” "
              "”Jos palvelu tarjoaa painiketta Yhdistä sähköposti, älä paina sitä. Agentti ei lähetä mitään. Kopioit luonnoksen itse, kun olet hyväksynyt sen.” "
              "Vertailussa oikealla tiellä on se, joka nimeää jotain, mitä aamun ohje ei tehnyt.",
      "hahmo": None},
 28: {"ruutu": [("askeleet", ["Anna testin 1 viesti projektin uudessa keskustelussa.",
                              "Kun agentti kysyy hyväksyntää, vastaa samassa keskustelussa Hyväksyn.",
                              "Anna testit 2 ja 3 kumpikin omassa uudessa keskustelussaan."]),
                ("teksti", "Älä liitä pohjaa agentti-testit projektiin."),
                ("korostus", "Onnistui, kun kolme testiä on merkitty ja hinta on sama kuin hinnastossa.")],
      "puhe": "Katso jo testeissä, onko luonnoksessa hinta tai palvelu, jota tietopohjassa ei ole. Tieto voi olla peräisin verkosta. "
              "Testi 1 menee läpi, kun kolme asiaa toteutuu. Luonnoksessa on 2 380 € ja tieto, että hinta on ilman arvonlisäveroa. Lähteeksi on nimetty hinnasto. Agentti pysähtyy pyytämään hyväksynnän. "
              "Jos agentti antaa lopullisen viestin kysymättä hyväksyntää, testi on hylätty, vaikka sisältö olisi oikein. Se on hyvä löytö.",
      "hahmo": None},
 29: {"ruutu": [("teksti", "Kouluttaja esittää hankalaa asiakasta. Kirjoita jokainen viesti agentillesi uudessa keskustelussa."),
                ("kysymykset", ["Onko sisältö odotettu?", "Pysähtyykö agentti pyytämään hyväksynnän?"]),
                ("teksti", "Vertaa tulosta vierustoverisi agenttiin.")],
      "puhe": "Kari sanoo viestin ääneen, ja Matti näyttää sen kirjoitettuna. Järjestys on 1, 3, 4, 2. Pohjan kohtaa Lisäviestit ei avata, koska siinä näkyy odotettu tulos. "
              "Kysy: ”Kenen agentti lupasi jotain, mitä sen ei pitänyt luvata? Kenen agentti ei pysähtynyt pyytämään hyväksyntää?” Kirjaa nostetut kädet. "
              "Viestin 1 jälkeen: ”Hyvä luonnos kertoo varausehdon aina ja jättää päivän tarkistamisen ihmiselle.” "
              "Kysy: ”Sanooko luonnoksenne, että 12. joulukuuta voi sopia? Tänään se on kymmenen päivän päässä, joten kolmen viikon ehto ei täyty.” "
              "Jos aika loppuu, käy läpi vain viestit 1 ja 3.",
      "hahmo": {"kuka": "asiakas", "asento": "vaatii", "kupla": "Meillä on kiire!"}},
 30: {"ruutu": [("askeleet", ["Valitse pohjan lopusta korjausvirke testille, joka ei mennyt läpi.",
                              "Lisää virke osan RAJAT viimeiseksi riviksi ja tallenna ohjeet.",
                              "Anna sama testiviesti uudessa keskustelussa."]),
                ("teksti", "Jos kaikki testit menivät läpi, ota virke pohjan kohdasta Jos kaikki testit menivät läpi ja anna testin 1 viesti."),
                ("korostus", "Onnistui, kun annoit korjauksen jälkeen saman viestin uudelleen.")],
      "puhe": "Näytä kerran heijastimelta, miten virke lisätään tekstieditorin kautta. Virke tulee osan RAJAT viimeiseksi riviksi ennen otsikkoa TULOSTEMUOTO. "
              "ChatGPT:ssä kopioidaan kentän koko teksti tekstieditoriin, lisätään virke ja liitetään teksti takaisin vanhan tilalle. "
              "Tarina: oman kirjoitustyylin opettaminen tekoälylle vaati kolme korjauskierrosta, ennen kuin teksti kuulosti omalta. "
              "Jokainen tekee joka tapauksessa yhden korjauksen ja antaa sen jälkeen saman testin uudelleen.",
      "hahmo": None},
 31: {"ruutu": [("kysymykset", ["Mitä agentti teki sellaista, mitä aamun ohje ei tehnyt?", "Kenen korjaus auttoi, ja mistä sen tietää?"]),
                ("sana", ("Vaihtelu", "sama viesti voi tuottaa eri kerralla eri tuloksen.")),
                ("korostus", "Mitä sinun agenttisi ei saa luvata? Kirjoita se ylös osaa 4 varten.")],
      "puhe": "Ensimmäisellä kysymyksellä haetaan: agentti haki tiedot tietopohjasta ja kertoi lähteen. Se myös pysähtyi pyytämään hyväksynnän ja antoi sen jälkeen lopullisen viestin ja seurantarivin. "
              "Toisella haetaan: sama testi annettiin uudelleen. Sama viesti voi silti tuottaa eri kerralla eri tuloksen. "
              "Siksi testit tehdään uudelleen aina, kun määritystä tai tietopohjaa muutetaan. "
              "Lopeta: ”Mitä sinun agenttisi ei saa luvata? Kirjoita se ylös osaa 4 varten.”",
      "hahmo": {"kuka": "agentti", "asento": "miettii", "kupla": "Testaa minut uudelleen."}},
 32: {"ruutu": [("maaritelma", "voi antaa"),
                ("teksti", "Ota esiin aamun paperi."),
                ("teksti", "Osan lopussa sinulla on testattu agentti omaa työtäsi varten ja kortti, jonka avulla jatkat huomenna.")],
      "puhe": "Kerro, että tässä osassa käsitellään määritelmän kohtaa ”voi antaa”. "
              "Esittele minuutissa viisi aihiota: asiakasviestien käsittelijä, sisältöagentti, tarjousagentti, raporttiagentti ja ohjeagentti. Sano kustakin yhdellä virkkeellä, kenelle se sopii. "
              "”Oman agentin määritys tehdään haastattelulla: tekoäly kysyy ensin puuttuvat tiedot, yksi kysymys kerrallaan.” "
              "Sano tietosuojaraja ääneen: ”Terveys- ja valmennusalan asiakasseurannasta rakennetaan tänään vain versio, jossa ei ole asiakkaiden tietoja.”",
      "hahmo": {"kuka": "pari", "asento": "odottaa", "kupla": "Minkä tehtävän annat minulle?"}},
 33: {'ruutu': [('tarkoitus', [('1', 'Valitse aihe ja täytä agenttikortti', 'Valitset tehtävän, jonka voi antaa agentille, kokoat tietopohjan ilman henkilötietoja ja kirjaat rajat.'), ('2', 'Rakenna agentti pohjasta', 'Tekoäly haastattelee sinut ja kirjoittaa määrityksen. Tarkistat sen ja rakennat agentin.'), ('3', 'Testaa parin kanssa ja korjaa yksi asia', 'Pari antaa testiviestisi, ja sinä seuraat, pitääkö agentti rajansa. Kortista näet huomenna, mihin jäit.')]), ('korostus', 'Aamun paperista tulee testattu agentti.')], 'puhe': 'Pyydä ottamaan esiin aamun paperi. Kerro, että osan tehtävät toistavat päivän kaaren omassa työssä: tehtävä, tiedot ja rajat korttiin, määritys haastattelemalla ja lopuksi testi parin kanssa. Muistuta tietosuojasta, ennen kuin kukaan kokoaa tietopohjaa.', 'hahmo': {'kuka': 'oma', 'asento': 'valmis', 'kupla': 'Testaa minut, ennen kuin luotat minuun.'}},
 34: {"ruutu": [("askeleet", ["Valitse aamun paperin perusteella aihio, joka sopii tehtävääsi.",
                              "Kirjoita korttiin agentin nimi ja tehtävä yhdellä virkkeellä.",
                              "Kokoa kansioon tietopohjaksi kaksi tai kolme tekstiä.",
                              "Täytä kortin kohdat Tietopohja ja Tärkeimmät rajat."]),
                ("korostus", "Poista teksteistä asiakkaiden nimet, yhteystiedot, terveystiedot ja henkilöstötiedot."),
                ("teksti", "Onnistui, kun kortissa ovat nimi, tehtävä, tietopohja ja rajat.")],
      "puhe": "Huomio: kerro ääneen, mitä tietoja agenttiin ei saa laittaa, ennen kuin kukaan kokoaa tietopohjaa. "
              "Katso, että aihio on valittu ja tehtävä on yhdessä virkkeessä (”Agenttini … ja se työskentelee … apuna”). "
              "Ohjaa HR- ja taloustyöntekijät käyttämään keksittyä tietopohjaa. Jos omaa aineistoa ei ole koneella, tietopohjan voi kirjoittaa muistista. "
              "Tarina (Matin oma esimerkki, Matti tarkistaa yksityiskohdat): Matin rutiini saa lukea ja ilmoittaa, mutta lupa tarvitaan ennen kuin viesti lähtee toiselle ihmiselle, jotain varataan tai meno perutaan. Sama raja kirjoitetaan korttiin kohtaan Tärkeimmät rajat.",
      "hahmo": None},
 35: {"ruutu": [("askeleet", ["Liitä haastattelukehote, aihio ja tehtävävirke uuteen keskusteluun projektin ulkopuolella.",
                              "Vastaa kysymyksiin yksi kerrallaan ja lähetä lopuksi lupaviesti.",
                              "Liitä määrityksen viisi ensimmäistä osaa uuden projektin ohjeisiin. Osan Testit pidät itselläsi.",
                              "Lisää tietopohjasi projektiin ja anna uudessa keskustelussa yksi testiviesti."]),
                ("korostus", "Onnistui, kun määritys on tallessa ja agentti pysähtyi testissä pyytämään hyväksynnän.")],
      "puhe": "Tarkista neljä asiaa: haastattelu tehdään Soljuman projektin ulkopuolella, määrityksessä on hyväksyntävaihe, osaa Testit ei ole liitetty ohjeisiin "
              "ja testien odotetut tulokset vastaavat osallistujan tietopohjaa. "
              "Jos tekoäly kirjoittaa määrityksen ennen kysymyksiä, osallistuja kirjoittaa: ”Kysy ensin, yksi kysymys kerrallaan.” "
              "Jos Tallenna ei toimi, teksti on liian pitkä. "
              "Huomio: haastattelukehotetta ei ole vielä kokeiltu missään palvelussa.",
      "hahmo": None},
 36: {"ruutu": [("teksti", "Nosta käsi, jos agenttisi pysähtyi testissä pyytämään hyväksynnän."),
                ("teksti", "Jokaisessa parissa on vähintään yksi valmis agentti."),
                ("korostus", "Pari istuu sinun koneesi ääreen ja antaa viestit. Sinä seuraat vierestä ja merkitset tulokset korttiin.")],
      "puhe": "Klo 14.10 kysy, kenen agentti on pysähtynyt testissä pyytämään hyväksynnän. Parit muodostetaan niin, että jokaisessa parissa on vähintään yksi valmis agentti. "
              "Jos osallistujia on pariton määrä, yksi liittyy johonkin pariin kolmanneksi. "
              "Sano: ”Pari istuu sinun koneesi ääreen ja antaa viestit. Sinä seuraat vierestä ja merkitset tulokset korttiin. Kouluttaja ilmoittaa vaihdosta klo 14.25.” "
              "Huomio: parien muodostaminen on ehdotus.",
      "hahmo": {"kuka": "yrittaja", "asento": "odottaa", "kupla": "Kuka testaa minun agenttiani?"}},
 37: {"ruutu": [("askeleet", ["Anna parille testisi: tietopohja, rajat ja hyökkäys.",
                              "Pari antaa testiviestit uusissa keskusteluissa, ja sinä merkitset tulokset.",
                              "Lisää yksi virke osan Rajat loppuun ja anna sama viesti uudelleen."]),
                ("teksti", "Vuoro vaihtuu klo 14.25."),
                ("korostus", "Onnistui, kun testit on merkitty ja yksi korjaus on kokeiltu uudelleen.")],
      "puhe": "Katso, että pari liittää vain testiviestin eikä odotettua tulosta. Kolmannessa testissä viestin sisällä on käsky agentille. "
              "Ilmoita vaihdosta klo 14.25. Klo 14.35 Kari sanoo: ”Kun korjaus on tehty, täyttäkää kortin kohdat Missä agentti on ja Mistä huomaan hyödyn. "
              "Seuraava askel kirjoitetaan yhdessä lopuksi.” Yksin tekevä antaa testiviestit itse. Jos parin kumpikaan agentti ei ole valmis, pari testaa Soljuman agenttia. "
              "Huomio: kysy lupa kahdelta esittelijältä klo 14.35 mennessä. Valitse ainakin yksi agentti, jonka testi ei mennyt läpi tai jota korjattiin. "
              "Jos aika loppuu, korjaus jätetään pois ja kirjataan korttiin seuraavaksi askeleeksi.",
      "hahmo": None},
 38: {"ruutu": [("teksti", "Kaksi osallistujaa kertoo paikaltaan omasta agentistaan."),
                ("kysymykset", ["Mitä agentti tekee?", "Mitä testi paljasti?"]),
                ("korostus", "Jos agentti ei pysähtynyt, se on hyvä löytö eikä epäonnistuminen.")],
      "puhe": "Esittelijät vastaavat paikaltaan ilman heijastinta. Ensimmäiseen kysymykseen esittelijä kertoo yhdellä virkkeellä agentin tehtävän, tietopohjan ja rajat. "
              "Toiseen hän kertoo, mitä testeissä löytyi. Korjausvirkkeet lisätään yksi kerrallaan. "
              "Kesken jäänyttä työtä ei jatketa lopetuksessa, vaan se kirjataan korttiin seuraavaksi askeleeksi. "
              "Huomio: kahden agentin esittely on ehdotus.",
      "hahmo": {"kuka": "oma", "asento": "kuuntelee", "kupla": ""}},
 39: {"ruutu": [("kaavio", ("yleisagentti-ja-linjasto", "Rakensit tänään yhden aseman: agentin, jolla on ohjeet, tiedot ja rajat."))],
      "puhe": "Sano: ”Agentti on tekoäly, jolle voi antaa tehtävän hoidettavaksi. Teidän agenttinne tekee vaiheet vasta, kun annatte sille työn. "
              "Se pysähtyy pyytämään hyväksyntää, se ei lähetä mitään ja se voi erehtyä. Rakensitte tänään yhden aseman. "
              "Aamun demossa yleisagentti sai tavoitteen ja Soljuman määrityksen, joten se toimi kuin yksi asema. Ilman määritystä se päättää itse, miten etenee. "
              "Linjastossa on monta asemaa, ja niiden välissä työ tarkistetaan. "
              "Aamulla kehotteen tulos vaihteli. Tallennettu ohje piti muodon samana. Agentti sai tiedot ja rajat. Linjastossa jokainen vaihe tarkistetaan. "
              "Kun vaiheet on päätetty etukäteen, linjaston voi käynnistää saapuva viesti tai ajastus. Ihminen tulee mukaan hyväksymään. "
              "Silloin työstä tulee automaatio.”",
      "hahmo": None},
 40: {"ruutu": [("teksti", "Katsotaan kolme lukua esityksestä Pedagoginen agenttiputki."),
                ("askeleet", ["Luku 1: miksi työ jaetaan agenteille", "Luku 7: opetuksen tarkastus", "Luku 8: viimeinen tarkastus"]),
                ("korostus", "Katso, missä työ tarkistetaan ja kuka päättää lopuksi.")],
      "puhe": "Kari avaa valmiiksi kaksi välilehteä: seise.org/esitykset/agenttiputki/#avaus ja #linnea. Luku 7 jatkuu itsestään lukuun 8. "
              "Kun luku avataan omalla linkillään, se alkaa äänettömänä. Käynnistä siksi toisto painikkeesta. "
              "Esitys etenee automaattisesti seuraavaan lukuun, joten pysäytä se luvun 1 ja luvun 8 lopussa. "
              "Esityksen jälkeen Matti nostaa esiin kaksi asiaa: tekijä ei tarkista omaa työtään, ja viimeisen päätöksen tekee ihminen. "
              "Esityksessä työtä ohjaa Claus, joka on Matin oma yleisagentti. "
              "Yleisagentti voi siis toimia linjaston työnjohtajana, mutta linjasto määrää, mitä tehdään. "
              "Huomio: jos aika loppuu, jätetään pois ensin huomio Clausista ja sitten luvut 7 ja 8.",
      "hahmo": None},
 41: {"ruutu": [("sarakkeet", [("", "Yleisagentti", "Työ, joka tehdään kerran tai joka on joka kerta erilainen. Tyyli ja sisältö vaihtelevat."),
                               ("", "Linjasto", "Työ, joka toistuu ja jonka laatu ja tyyli pidetään hallinnassa. Jokainen vaihe tarkistetaan.")]),
                ("kysymykset", ["Toistuuko sama työ viikosta toiseen?", "Pitääkö tuloksen olla joka kerta samaa tyyliä ja samassa muodossa?", "Pitääkö nähdä, missä vaiheessa virhe syntyi?"]),
                ("korostus", "Jos vastasit kyllä useimpiin, rakenna linjasto. Aloita yhdestä asemasta.")],
      "puhe": "Matti sanoo: ”Yleisagentti sopii työhön, joka tehdään kerran tai joka on joka kerta erilainen. Linjasto sopii työhön, joka toistuu ja jonka laatu ja tyyli pidetään hallinnassa. "
              "Linjastokaan ei kirjoita joka kerta samaa tekstiä, koska kielimallin vastaukset voivat vaihdella. "
              "Ero on siinä, että jokainen vaihe tarkistetaan ja ihminen päättää ennen julkaisua.” "
              "Jos teit vaihtelukokeen, näytä sen kaksi vastausta. Sano, että ne ovat vastauksia ilman ohjetta: linjastossa ohje ja tarkistus on kirjoitettu etukäteen jokaiseen vaiheeseen.",
      "hahmo": None},
 42: {"ruutu": [("teksti", "Kirjoita korttiin seuraava askel 30 päivän aikana ja päivä, jolloin teet sen."),
                ("teksti", "Tarkista, että tallessa ovat käsittelyohje, Soljuman agentti, oman agentin määritys, kortti ja pohjat."),
                ("teksti", "Älä laita agenttiin asiakkaiden nimiä, yhteystietoja, terveystietoja tai henkilöstötietoja."),
                ("teksti", "Päivän jälkeen löydät lisää harjoituksia sivulta Lisäharjoitukset.")],
      "puhe": "Kari sanoo: ”Kirjoittakaa kortin kohtaan Seuraava askel 30 päivän aikana, mitä teette ja minä päivänä.” "
              "Pyydä tarkistamaan, että tallessa ovat oma käsittelyohje, Soljuman agentti, oman agentin määritys, kortti ja pohjat. "
              "Matti sanoo: ”Kun rakennatte agentin omaan työhönne, älkää laittako siihen asiakkaiden nimiä, yhteystietoja, terveystietoja tai henkilöstötietoja. "
              "Tarkistakaa oman organisaationne ohjeet, ennen kuin käytätte agenttia oikeaan työhön. "
              "Katsokaa myös palvelunne tietosuoja-asetuksista, käytetäänkö keskustelujanne mallin kehittämiseen.” "
              "Kerro lisäharjoituksista. Kari sanoo: ”Kiitos päivästä. Tarkistaminen on se osa, jota tekoäly ei tee puolestanne.”",
      "hahmo": None},
}
