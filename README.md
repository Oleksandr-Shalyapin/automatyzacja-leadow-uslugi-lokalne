# Projekt automatyzacji AI dla lokalnych firm usługowych

Branża docelowa: firmy o wysokiej wartości zlecenia — remonty, klimatyzacja,
fotowoltaika, pompy ciepła, okna, nieruchomości.

## Problem
Właściciel firmy usługowej pracuje na budowie/u klienta i nie odbiera
telefonów ani nie odpowiada na formularze przez wiele godzin. Klient, który
nie dostanie odpowiedzi szybko, pisze do kolejnej firmy. Jedno utracone
zlecenie to często kilkanaście–kilkadziesiąt tysięcy złotych przychodu.

## Rozwiązanie (automatyzacja)
Dla każdego zapytania (formularz, e-mail, wiadomość, nieodebrane połączenie)
system:

1. **Odpowiada natychmiast** — podziękowanie, 2–3 pytania kwalifikujące
   (zakres, lokalizacja, termin) i propozycja wizyty pomiarowej.
2. **Ocenia priorytet leada** — szacowany budżet i pilność; najcenniejsze
   zapytania generują alert do właściciela („zadzwoń dziś").
3. **Pilnuje follow-upów** — przypomnienia po 2 h, 24 h i 3 dniach, jeśli
   klient nie odpowiedział. Większość firm nie robi żadnego follow-upu.
4. **Raportuje** — dzienny/tygodniowy raport: liczba zapytań, wartość
   pipeline, umówione wizyty, leady bez odpowiedzi.

Ceny i ostateczne terminy zawsze potwierdza człowiek; AI nie obiecuje
wycen w imieniu firmy.

## Co zawiera ta demonstracja
- `zapytania_przykladowe.csv` — 8 przykładowych zapytań klientów.
- `automatyzacja_zapytan.py` — działający prototyp: priorytetyzacja,
  natychmiastowe odpowiedzi, plan follow-upów, raport.
  Uruchomienie: `python3 automatyzacja_zapytan.py`
- `leady.csv` i `raport.md` — wynik działania prototypu.

W wersji produkcyjnej odpowiedzi redaguje model językowy w tonie firmy,
a wysyłka odbywa się przez jej e-mail/SMS/komunikator (np. przez Make/n8n).

## Matematyka celu: 10 tys. zł miesięcznie po 6 miesiącach
- Model: opłata wdrożeniowa + miesięczny abonament za automatyzację i raporty.
- Cel: **5 klientów × 2 000 zł/mies. = 10 000 zł/mies.** przychodu
  powtarzalnego (opłaty wdrożeniowe to dodatkowy przychód po drodze).
- Dla firmy, której jedno zlecenie jest warte 20–90 tys. zł, abonament
  2 tys. zł zwraca się, jeśli system uratuje jedno zlecenie na kilka miesięcy.
- Ceny są hipotezą do zwalidowania w rozmowach z właścicielami, nie danymi
  rynkowymi.

## Plan na 6 miesięcy (ponad 10 h/tydzień, budżet 5–20 tys. zł)
- **Miesiąc 1:** 15–20 rozmów z właścicielami firm usługowych, demo na ich
  przykładzie, 1 płatny pilot.
- **Miesiące 2–3:** wdrożenie pilota, pomiar (czas odpowiedzi, umówione
  wizyty), pozyskanie klientów 2–3, pierwsza opinia/referencja.
- **Miesiące 4–6:** klienci 4–5, standaryzacja wdrożenia do 1 tygodnia,
  podniesienie ceny dla nowych klientów po udowodnieniu efektów.

## Jak mierzyć sukces u klienta
- Czas pierwszej odpowiedzi (cel: poniżej 5 minut, 24/7).
- Odsetek zapytań z umówioną wizytą pomiarową.
- Liczba leadów odzyskanych przez follow-up.
- Wartość pipeline objętego systemem.

## Ryzyka i zabezpieczenia
- **Obietnice AI:** system nie podaje cen ani nie gwarantuje terminów bez
  potwierdzenia właściciela.
- **RODO i zgody:** kontakt tylko w odpowiedzi na zapytanie klienta firmy;
  dane leadów należą do firmy, przechowujemy je minimalnie.
- **Jakość odpowiedzi:** szablony zatwierdzane przez właściciela, okres
  testowy z ręczną akceptacją wysyłek.
