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
