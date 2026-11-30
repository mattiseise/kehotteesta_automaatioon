# Demon valmistelu (osa 1)

Tämä tiedosto kuuluu osan 1 kohtaan Demo. Demo on ehdotus, ja se on aiemman kouluttajan demon pienempi versio.

## Demokansio

Valmista demokansiota ei toimiteta. Kokoa se koulutuksen sivun Tiedostot-kohdan tiedostoista näin:

```text
soljuma-demo
  saapuneet
    asiakasviesti-2.txt
  tietopohja
    palvelukuvaus.md
    hinnasto.md
    ukk.md
  agentti-soljuma.md
  luonnokset
  seuranta.csv
```

- Kopioi kansioihin `saapuneet` ja `tietopohja` Soljuman tiedostot sellaisinaan. Kansioon `saapuneet` tulee vain asiakasviesti-2.txt. Asiakasviestiä 1 ei laiteta kansioon, koska sen puuttuvat tiedot ovat vastaus osan 2 tehtävään 1.
- Tiedostoon `agentti-soljuma.md` tulee pohjan `agentti-soljuma.md` koodilohkon teksti. Näin heijastimella näkyy sama teksti, jonka osallistujat liittävät osan 3 loppupuolella projektin ohjeisiin.
- Kansio `luonnokset` on tyhjä.
- Tiedostossa `seuranta.csv` on vain otsikkorivi:

```text
Asiakas;Organisaatio;Luokka;Puuttuvat tiedot;Tila
```

- Älä laita kansioon tiedostoa `agentti-testit.md` äläkä muuta aineistoa. Agentti käyttää kaikkea, mitä kansiossa on.

Tee kansiosta kaksi kopiota. Demokopio pysyy alkutilassa demoon asti. Harjoituskopiolla harjoittelet demon etukäteen. Harjoituskopion tulokset ovat varalla, jos suora demo ei onnistu.

## Agentille annettava tavoite

Anna tavoite sanasta sanaan näin:

```text
Käsittele kansion saapuneet kaikki viestit yksi kerrallaan tiedoston agentti-soljuma.md mukaan. Näytä jokaisesta viestistä yhteenveto ja vastausluonnos ja pysähdy pyytämään hyväksyntä. Tallenna luonnos omana tiedostonaan kansioon luonnokset ja lisää rivi tiedostoon seuranta.csv vasta, kun olen hyväksynyt luonnoksen. Älä lähetä mitään.
```

Määrityksen vaiheessa 6 sanotaan sama asia: jos agenttia on pyydetty tallentamaan viesti tai seurantarivi, se tallentaa ne vasta hyväksynnän jälkeen.

## Harjoituskerta

Mittaa harjoituskerralla, kauanko agentin työ kestää. Jos viestin käsittely vie yli kuusi minuuttia, näytä loppu tallenteelta.

## Avoimet päätökset

- Työkalu: ChatGPT Work vai Claude Cowork, ja selain vai tietokoneen käyttö.
- Vetäjä: kuka näyttää demon ja kuka päättää hyväksyntäkohdassa.
- Tehtävä: kelpaako ehdotus vai tehdäänkö jokin muu Soljuman tehtävä. Jos ehdotukseen päädytään, demossa käsitellään asiakasviesti 2 (Matti 15.11.2026).
