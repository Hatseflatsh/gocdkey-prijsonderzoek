#!/usr/bin/env python3
"""Koppel de twee volledige weeklijsten. Python 3.9+, geen extra pakketten."""
import argparse
import csv
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen


BRON = "https://raw.githubusercontent.com/Hatseflatsh/nl-game-prijzen-dataset/4455dfd35f015607ad52ae70853b46edb10735ea/"
CONTROLE = {
    "2026-11-30": "37bc3cfcf376c2a87ffa9e2a06cf55b86379fbde70bc66531291bfdf8b978659",
    "2026-12-07": "58ce98812f3de6bfa72b51b8060339952fe7e1f96d93ee0fc3c1ccaa578dde97",
}
PRIJS = "current_price_eur"


def lees(datum, map_pad):
    bestand = f"deals-{datum}.csv"
    if map_pad is None:
        with urlopen(BRON + bestand, timeout=30) as antwoord:
            inhoud = antwoord.read()
    else:
        inhoud = (map_pad / bestand).read_bytes()
    if sha256(inhoud).hexdigest() != CONTROLE[datum]:
        raise ValueError(f"{bestand} wijkt af van het bronbestand. Controleer ook de regeleinden.")
    rijen = {}
    for rij in csv.DictReader(inhoud.decode("utf-8").splitlines()):
        paar = rij["slug"], rij["platform"]
        if rij["measured_date"] != datum or not all(paar) or paar in rijen:
            raise ValueError(f"Ongeldige of dubbele waarneming in {bestand} voor {paar}")
        rijen[paar] = rij
    if len(rijen) != 50:
        raise ValueError(f"{bestand} heeft geen 50 unieke combinaties")
    return rijen


def velden(rij):
    if rij is None:
        return [""] * 4
    return [rij["store"], format(Decimal(rij[PRIJS]), ".2f"),
            rij["discount_pct"], format(Decimal(rij["regular_price_eur"]), ".2f")]


def vergelijk(map_pad, uitvoer):
    voor, na = [lees(datum, map_pad) for datum in CONTROLE]
    beide = voor.keys() & na.keys()
    alles = voor.keys() | na.keys()
    verschillen = {k: Decimal(na[k][PRIJS]) - Decimal(voor[k][PRIJS]) for k in beide}
    with uitvoer.open("w", encoding="utf-8", newline="") as stream:
        tabel = csv.writer(stream, lineterminator="\n")
        kolommen = ["winkel", "prijs_eur", "korting_pct", "referentie_eur"]
        tabel.writerow(["slug", "platform", "titel", "aanwezig"] +
                       [f"{naam}_{datum}" for datum in CONTROLE for naam in kolommen] +
                       ["verschil_eur"])
        for k in sorted(alles):
            basis = voor.get(k) or na[k]
            status = "beide" if k in beide else basis["measured_date"]
            delta = format(verschillen[k], ".2f") if k in beide else ""
            tabel.writerow([*k, basis["title"], status, *velden(voor.get(k)), *velden(na.get(k)), delta])
    print("Aantal unieke combinaties", len(alles))
    print("Alleen op de eerste datum", len(voor.keys() - na.keys()))
    print("Alleen op de tweede datum", len(na.keys() - voor.keys()))
    print("Op beide datums", len(beide))
    print("Zelfde prijs en winkel", sum(v == 0 and voor[k]["store"] == na[k]["store"]
                                       for k, v in verschillen.items()))
    print("Zelfde prijs, andere winkel", sum(v == 0 and voor[k]["store"] != na[k]["store"]
                                            for k, v in verschillen.items()))
    print("Duurder", sum(v > 0 for v in verschillen.values()))
    print("Goedkoper", sum(v < 0 for v in verschillen.values()))
    print("Som van de prijsverschillen in euro", format(sum(verschillen.values()), ".2f"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bronmap", type=Path, help="Map met de twee oorspronkelijke CSV's voor offline gebruik")
    parser.add_argument("--uitvoer", type=Path, default=Path("controle.csv"), help="Naam voor de nieuwe CSV")
    opties = parser.parse_args()
    vergelijk(opties.bronmap, opties.uitvoer)
