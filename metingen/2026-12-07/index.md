---
layout: onderzoek
title: "Welke gameaanbiedingen stonden een week later weer in de top 50?"
permalink: /metingen/2026-12-07/
feed_published_at: 2026-12-12T11:57:00Z
---

# Welke gameaanbiedingen stonden een week later weer in de top 50?

**20 van de 50** aanbiedingen uit de weeklijst van GoCDKey van 30 november 2026 kwamen op 7 december terug voor hetzelfde spel en platform. Bij 15 bleef de getoonde prijs gelijk en bij 5 steeg hij. De overige 30 vielen buiten de tweede lijst. Of die aanbiedingen ook afliepen, weten we niet.

Bij [Suicide Squad: Kill the Justice League voor pc](https://gocdkey.nl/game/suicide-squad-kill-the-justice-league) stond beide keren **95% korting**. Toch ging de prijs van € 3,20 bij WinGameStore naar € 3,49 bij Steam. Tegenover de referentieprijs van € 69,99 rond je beide kortingen af op 95%. Wie naar de prijs zelf keek, zag een stijging van € 0,29, ruim 9% van de eerste aanbiedingsprijs.

[Download de volledige vergelijking (CSV, 80 rijen)](vergelijking.csv) · [Bekijk de berekening in Python](https://github.com/Hatseflatsh/gocdkey-prijsonderzoek/blob/main/metingen/2026-12-07/vergelijk.py)

## De vijf prijsstijgingen

Alle twintig terugkerende aanbiedingen waren voor pc. Bij de vijf met een hogere prijs vermeldde de tweede lijst ook een andere winkel. De tabel vergelijkt dus de aanbiedingen op de twee datums. Hoe een individuele winkel zijn prijs aanpaste, valt er niet uit af te leiden.

| Pc-game | 30 november | 7 december | Verschil |
| --- | --- | --- | ---: |
| Agents of Mayhem | € 1,49 bij Steam | € 1,90 bij Muve | +€ 0,41 |
| Suicide Squad: Kill the Justice League | € 3,20 bij WinGameStore | € 3,49 bij Steam | +€ 0,29 |
| LEGO The Incredibles | € 1,76 bij GamesPlanet DE | € 1,99 bij Steam | +€ 0,23 |
| Heads Up! Phones Down Edition | € 1,75 bij Fanatical | € 1,95 bij AllYouPlay | +€ 0,20 |
| Great Houses of Calderia | € 1,10 bij GamesPlanet FR | € 1,22 bij IndieGala Store | +€ 0,12 |

Voor de twintig terugkerende spellen samen kwam de som van de vermelde prijzen uit op € 21,35 en een week later op € 22,60. Het verschil van € 1,25 komt volledig van de vijf spellen in de tabel. Bij dertien andere spellen bleven prijs en winkel gelijk. Bij *Airport Madness 3D* en *Airport Madness 3D: Volume 2* wisselden WinGameStore en MacGameStore van plaats. Beide spellen kostten op beide meetmomenten € 1,00 per stuk.

## Zo controleer je een deal die je eerder zag

1. **Kies dezelfde uitvoering.** Op 30 november stond Battlefield 1 voor [pc](https://gocdkey.nl/game/battlefield-1) voor € 1,99 in de lijst en voor [Xbox](https://gocdkey.nl/game/battlefield-1-xbox) voor € 0,99. Wie alleen op de titel zoekt, kan de Xbox-prijs ten onrechte als richtprijs voor de pc-versie gebruiken.
2. **Noteer het bedrag en de winkel.** Een afgerond kortingspercentage kan gelijk blijven terwijl je meer betaalt. Controleer bij een andere verkoper ook de editie, de regio en het account waarop je activeert. Die details ontbreken in de weeklijsten.
3. **Kijk verder dan de ranglijst.** Zie je het spel niet meer bij de [actuele aanbiedingen](https://gocdkey.nl/deals), zoek het dan op naam op. Ook andere, grotere kortingen kunnen een aanbieding uit de top 50 verdringen. Controleer vóór aankoop het totaal in de winkelmand voor Nederland.

## Wat de weeklijsten meten

GoCDKey.nl, een prijsvergelijker van Linktool B.V., publiceert via zijn [openbare prijsgegevens](https://gocdkey.nl/data) een lijst met vijftig hoge kortingen. We vergeleken beide volledige exports. De eerste bevatte 46 pc- en 4 Xbox-vermeldingen, de tweede 46 pc- en 4 Switch-vermeldingen. De laagste vermelde korting bedroeg op die datums respectievelijk 95% en 94%.

We koppelden de rijen op de combinatie van speladres (`slug`) en platform (`platform`). Een uitbreiding met een eigen adres telt apart. Zo blijft de upgrade van Suicide Squad gescheiden van het basisspel. Er waren 20 combinaties in beide lijsten, 30 alleen in de eerste en 30 alleen in de tweede. De 20 gedeelde combinaties hadden elk op beide meetmomenten dezelfde referentieprijs.

We vergelijken gepubliceerde europrijzen, zonder afzonderlijke kassacontrole. De gegevens tonen twee momentopnamen. Ze zeggen niets over de tussenliggende dagen, de duur van een aanbieding of de prijs van een ontbrekende titel. De uitkomst geldt alleen voor deze twee selecties met hoge kortingen. Je kunt er geen algemeen advies over een week wachten met kopen uit afleiden.

## Zelf narekenen

De oorspronkelijke CSV-bestanden van [30 november](https://github.com/Hatseflatsh/nl-game-prijzen-dataset/blob/4455dfd35f015607ad52ae70853b46edb10735ea/deals-2026-11-30.csv) en [7 december](https://github.com/Hatseflatsh/nl-game-prijzen-dataset/blob/4455dfd35f015607ad52ae70853b46edb10735ea/deals-2026-12-07.csv) staan vast op dezelfde GitHub-versie. In de vergelijking betekent een leeg veld dat de waarneming ontbreekt. Een verschil van `0.00` betekent dat de twee prijzen gelijk waren. Het verschil is de prijs op 7 december min die op 30 november, in euro’s.

[Download het controlescript](vergelijk.py) en voer in dezelfde map met Python 3.9 of hoger de volgende opdracht uit.

    python3 vergelijk.py

Het script haalt beide bronbestanden op, controleert hun SHA-256-waarden en schrijft `controle.csv`. Met `python3 vergelijk.py --bronmap .` gebruik je de twee originele CSV-bestanden uit dezelfde map zonder internetverbinding.

**Bronvermelding** · GoCDKey.nl (Linktool B.V.), *Welke gameaanbiedingen stonden een week later weer in de top 50?*, 12 december 2026. GoCDKey kan commissie ontvangen via winkellinks op de vergelijkingssite. De links in dit onderzoek verwijzen naar de gegevens, spelpagina’s en vergelijkingen.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "Gameaanbiedingen in twee Nederlandse top 50-lijsten op 30 november en 7 december 2026",
  "description": "Vergelijking van 80 unieke spel- en platformcombinaties uit twee weeklijsten van GoCDKey. Prijzen in euro, vermelde winkels, referentieprijzen en kortingspercentages per meetmoment. Alleen voor de 20 terugkerende combinaties is het prijsverschil berekend.",
  "datePublished": "2026-12-12",
  "inLanguage": "nl",
  "url": "https://hatseflatsh.github.io/gocdkey-prijsonderzoek/metingen/2026-12-07/",
  "creator": {"@type": "Organization", "name": "GoCDKey.nl", "url": "https://gocdkey.nl/data"},
  "temporalCoverage": ["2026-11-30", "2026-12-07"],
  "spatialCoverage": {"@type": "Place", "name": "Nederland"},
  "isBasedOn": [
    "https://github.com/Hatseflatsh/nl-game-prijzen-dataset/blob/4455dfd35f015607ad52ae70853b46edb10735ea/deals-2026-11-30.csv",
    "https://github.com/Hatseflatsh/nl-game-prijzen-dataset/blob/4455dfd35f015607ad52ae70853b46edb10735ea/deals-2026-12-07.csv"
  ],
  "distribution": {
    "@type": "DataDownload",
    "encodingFormat": "text/csv",
    "contentUrl": "https://hatseflatsh.github.io/gocdkey-prijsonderzoek/metingen/2026-12-07/vergelijking.csv"
  }
}
</script>
