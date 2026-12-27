#!/usr/bin/env python3
"""Przykładowa automatyzacja AI dla lokalnych firm usługowych.

Demonstracja (bez kluczy API): czyta zapytania klientów z pliku CSV,
ocenia priorytet leada, przygotowuje natychmiastową odpowiedź z propozycją
terminów wizyty, planuje follow-upy i generuje raport dla właściciela.
W wersji produkcyjnej odpowiedzi redaguje model językowy, wysyłka odbywa się
przez e-mail/SMS/komunikator firmy, a ceny i terminy potwierdza człowiek.
"""

import csv
from pathlib import Path

BASE = Path(__file__).parent
INPUT = BASE / "zapytania_przykladowe.csv"
OUTPUT_CSV = BASE / "leady.csv"
OUTPUT_MD = BASE / "raport.md"

TERMINY = "jutro o 10:00 albo pojutrze o 17:30"


def priorytet(budzet: int, pilne: bool) -> str:
    if pilne or budzet >= 30000:
        return "wysoki"
    if budzet >= 10000:
        return "średni"
    return "niski"


def odpowiedz(imie: str, usluga: str) -> str:
    return (
        f"Dzień dobry {imie}, dziękujemy za zapytanie o usługę: {usluga}. "
        f"Żeby przygotować rzetelną wycenę, proponujemy krótką wizytę pomiarową "
        f"— czy pasuje {TERMINY}? Jeśli inny termin jest lepszy, proszę dać znać, "
        f"dopasujemy się."
    )


def main() -> None:
    with INPUT.open(encoding="utf-8") as f:
        zapytania = list(csv.DictReader(f))

    leady = []
    for z in zapytania:
        budzet = int(z["budzet_szac"])
        pilne = z["pilne"].strip().lower() == "tak"
        p = priorytet(budzet, pilne)
        leady.append(
            {
                "imie": z["imie"],
                "usluga": z["usluga"],
                "budzet_szac_zl": budzet,
                "kanal": z["kanal"],
                "priorytet": p,
                "odpowiedz_natychmiastowa": odpowiedz(z["imie"], z["usluga"]),
                "follow_up": "po 2 h, po 24 h i po 3 dniach, jeśli brak odpowiedzi",
                "akcja_wlasciciela": (
                    "ALERT: zadzwoń dziś" if p == "wysoki" else "przejrzyj w raporcie dziennym"
                ),
            }
        )

    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(leady[0].keys()))
        writer.writeheader()
        writer.writerows(leady)

    pipeline = sum(l["budzet_szac_zl"] for l in leady)
    wysokie = [l for l in leady if l["priorytet"] == "wysoki"]

    linie = [
        "# Raport leadów — automatyzacja AI dla usług lokalnych",
        "",
        f"- Zapytań przetworzonych: **{len(leady)}** (każde z natychmiastową odpowiedzią)",
        f"- Szacowana wartość zapytań (pipeline): **{pipeline:,} zł**".replace(",", " "),
        f"- Leadów o wysokim priorytecie (alert do właściciela): **{len(wysokie)}**",
        "",
        "## Leady według priorytetu",
        "",
    ]
    for l in sorted(leady, key=lambda x: -x["budzet_szac_zl"]):
        linie.append(
            f"- **{l['imie']}** — {l['usluga']}, budżet ok. {l['budzet_szac_zl']:,} zł, priorytet: {l['priorytet']}, akcja: {l['akcja_wlasciciela']}".replace(",", " ")
        )
    linie += ["", "## Przykładowe natychmiastowe odpowiedzi", ""]
    for l in leady:
        linie.append(f"### {l['imie']} ({l['usluga']}, priorytet: {l['priorytet']})")
        linie.append(f"> {l['odpowiedz_natychmiastowa']}")
        linie.append(f"Follow-up: {l['follow_up']}.")
        linie.append("")

    OUTPUT_MD.write_text("\n".join(linie), encoding="utf-8")
    print(f"Przetworzono {len(leady)} zapytań, pipeline {pipeline} zł, alertów: {len(wysokie)}")
    print(f"Zapisano: {OUTPUT_CSV.name}, {OUTPUT_MD.name}")


if __name__ == "__main__":
    main()
