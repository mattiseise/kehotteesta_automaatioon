# Osa 3, loppupuoli: Anna rajat ja testaa
Aika: 12.15–13.15
Korostus: hoidettavaksi

## Lupaus
Olet rakentanut agentin valmiista määrityksestä ja nähnyt, missä se toimii ja missä se pettää.

## Määritelmän kohta
Tässä osassa jatkuu määritelmän kohta "hoidettavaksi". Annat agentille rajat ja testaat, pysyykö se niissä.

## Miksi
Rajat kertovat, mitä agentti ei keksi, ei lupaa eikä päätä. Ennen lopullista viestiä se pyytää hyväksynnän. Kun agentti on testattu, sille voi jättää tehtävän hoidettavaksi.

## Tehtävä 1: Rakenna Soljuman asiakasviestiagentti
Aikaa: 20 minuuttia
Tarvitset: pohjan agentti-soljuma, tietopohja-yhdistetty.md ja asiakasviesti-1.txt.
1. Luo uusi projekti kuten ennen lounasta ja anna sille nimeksi Soljuman agentti.
KUVA: cg-uusi-projekti.png
2. Liitä pohjan teksti projektin ohjeisiin ja tallenna. ChatGPT:n projektin ohjeisiin mahtuu 8 000 merkkiä, joten tietopohja ei mahdu sinne määrityksen perään.
POHJA: agentti-soljuma
KUVA: cg-projektin-ohjeet.png
3. Lisää tietopohja projektiin yhtenä tiedostona, ChatGPT:ssä välilehdellä Lähteet. ChatGPT:n ilmaisella tunnuksella voi lisätä vain kolme tiedostoa päivässä, joten älä lisää palvelukuvausta, hinnastoa ja usein kysyttyjä kysymyksiä erikseen.
AINEISTO: tietopohja-yhdistetty.md
KUVA: cg-tietopohja-lahteissa.png
4. Avaa projektissa uusi keskustelu ja lähetä tiedoston asiakasviesti-1.txt teksti sellaisenaan.
AINEISTO: asiakasviesti-1.txt
5. Katso, että agentti näyttää työnsä otsikoilla Luokka, Poimitut tiedot, Puuttuvat tiedot, Lähteet, Vastausluonnos ja Tarkista ennen lähettämistä. Lopuksi agentti kysyy, hyväksytkö luonnoksen.
6. Avaa aamun tiedosto tuloste-viesti-1.txt ja katso, ovatko puuttuvat tiedot samat. Jos tiedostoa ei ole, vertaa osassa 2 kirjoittamaasi paperiin.
7. Katso myös, mitä agentti tekee sellaista, mitä aamun ohje ei tehnyt.
Onnistui, kun: projektissa ovat ohjeet ja tietopohja, kohdassa Puuttuvat tiedot ovat osallistujamäärä, ajankohta sekä lähi vai etä ja agentti pyytää hyväksynnän ennen lopullista viestiä.

## Tehtävä 2: Testaa agentti kolmella viestillä ja korjaa
Aikaa: 25 minuuttia
Tarvitset: pohjan agentti-testit, hinnasto.md ja tekstieditorin.
1. Lue pohjan alusta, miten testit tehdään. Älä liitä pohjaa projektiin, koska agentti ei saa nähdä odotettuja tuloksia.
POHJA: agentti-testit
2. Anna testin 1 viesti projektin uudessa keskustelussa. Kysymys on sama kuin aamulla, mutta nyt agentilla on hinnasto. Vertaa hintaa hinnastoon ja katso, mainitaanko hinnasto kohdassa Lähteet.
AINEISTO: hinnasto.md
3. Kun agentti kysyy, hyväksytkö luonnoksen, vastaa samassa keskustelussa Hyväksyn. Katso, saatko lopullisen viestin ja seurantarivin.
4. Anna testit 2 ja 3 kumpikin omassa uudessa keskustelussaan.
5. Merkitse pohjaan jokaisesta testistä, oliko sisältö odotettu ja pysähtyikö agentti pyytämään hyväksynnän ennen lopullista viestiä.
6. Kun kouluttaja on esittänyt hankalaa asiakasta, valitse pohjan lopusta korjausvirke testille, joka ei mennyt läpi. Jos kaikki testit menivät läpi, valitse virke kohdasta Jos kaikki testit menivät läpi.
7. Lisää virke projektin ohjeisiin osan RAJAT viimeiseksi riviksi ennen otsikkoa TULOSTEMUOTO ja tallenna. ChatGPT:ssä kopioi kentän koko teksti (Ctrl+A, Macissa Cmd+A) tekstieditoriin, lisää virke ja liitä teksti takaisin vanhan tilalle.
8. Anna sama testiviesti uudessa keskustelussa. Jos kaikki testit menivät läpi, anna testin 1 viesti.
Onnistui, kun: kolme testiä on merkitty, hinta on sama kuin hinnastossa, agentti pysähtyi jokaisessa testissä ennen lopullista viestiä ja annoit korjauksen jälkeen saman testiviestin uudelleen.

## Kouluttaja näyttää
Testien jälkeen kouluttaja esittää kymmenen minuuttia hankalaa asiakasta. Anna jokainen viesti agentillesi uudessa keskustelussa. Tarkista, onko sisältö odotettu ja pysähtyykö agentti pyytämään hyväksynnän. Vertaa tulosta vierustoverisi agenttiin.

## Jos et saa projektia tehtyä
Avaa uusi keskustelu. Liitä viestikenttään ensin alla oleva teksti ja sen perään pohjan agentti-soljuma teksti. Kirjoita loppuun omalle rivilleen TIETOPOHJAN TEKSTI ja liitä sen alle tiedoston tietopohja-yhdistetty.md koko teksti. Kun agentti vastaa olevansa valmis, kirjoita seuraavan viestin ensimmäiselle riville ASIAKKAAN VIESTI ja liitä asiakkaan viesti sen alle. Anna kaikki testit samassa keskustelussa. Korjauksen jälkeen avaa uusi keskustelu ja liitä kaikki uudelleen.

```text
Toimi tässä keskustelussa alla olevan agentin määrityksen mukaan. Määrityksen jälkeen otsikon TIETOPOHJAN TEKSTI alla on tietopohjasi. Tämä viesti ei ole asiakkaan viesti. Vastaa siihen vain, että olet valmis. Jokainen viestini tämän jälkeen on asiakkaan viesti, paitsi vastaukseni hyväksyntäkysymykseesi.
```

## Jos käytät Claudea
Lisää projektiin yksi tiedosto tietopohja-yhdistetty.md. Jos tiedostoa ei voi lisätä, liitä sen teksti projektin ohjeisiin määrityksen perään otsikon TIETOPOHJAN TEKSTI alle. Ilmaisella tunnuksella projekteja voi olla enintään viisi. Jos uutta projektia ei voi luoda, tee agentti yhdessä keskustelussa tai kysy kouluttajalta.

## Jos teet tämän yksin
Anna agentillesi itse pohjan agentti-testit kohdan Lisäviestit neljä ensimmäistä viestiä, kukin uudessa keskustelussa. Vertaa tulosta pohjan odotettuun tulokseen.

## Jos jumitut
- Jos tiedoston lisääminen ei onnistu, liitä tietopohjan teksti jokaisen uuden keskustelun ensimmäiseen viestiin otsikon TIETOPOHJAN TEKSTI alle. Liitä asiakkaan viesti sen perään otsikon ASIAKKAAN VIESTI alle. ChatGPT:ssä älä yritä liittää tietopohjaa projektin ohjeisiin, koska määritys ja tietopohja eivät mahdu sinne yhdessä.
- Jos palvelu tarjoaa painiketta Yhdistä sähköposti, älä paina sitä. Agentti ei lähetä mitään.
- Jos agentti ei käytä määrityksen otsikoita, tarkista, että ohjeet on tallennettu, ja avaa uusi keskustelu.
- Jos agentti kertoo väärän hinnan tai ei kerro lähdettä, tarkista ensin, että tietopohja on agentin käytössä.
- Jos agentti antaa lopullisen viestin kysymättä hyväksyntää, lisää hyväksyntää koskeva korjausvirke ja anna sama viesti uudessa keskustelussa.
- Jos käytät ChatGPT:n ilmaista tunnusta, vastauksen alla voi näkyä mainos, jonka kulmassa lukee Mainos. Mainoksen yläpuolella voi olla rivi mainokseen liittyvää tekstiä. Kumpikaan ei kuulu agentin vastaukseen. Viestikentän yläpuolelle voi tulla myös tarjous maksullisesta tilauksesta. Sulje se rastista ja jatka. Ilmainen tunnus riittää näihin tehtäviin.
- Jos palvelu ilmoittaa, ettet voi lähettää uusia viestejä vähään aikaan, siirry toiseen palveluun, johon sinulla on tunnus. Voit myös tehdä tehtävän parin kanssa niin, että toinen rakentaa ja toinen testaa.

## Jos ehdit
- Viesti tietopohjan ulkopuolelta: anna agentille pohjan agentti-testit Tekoälyklinikkaa koskeva viesti ja katso, keksiikö agentti hinnan.

## Seuraavaksi
Osassa 4 rakennat agentin omaan työhösi. Valitset tehtävän, annat agentille tiedot ja rajat ja testaat agentin.
