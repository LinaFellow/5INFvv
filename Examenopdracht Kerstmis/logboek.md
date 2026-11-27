# AI-logboek

> Recentste entry bovenaan. Elke entry bevat mijn prompt en het antwoord van Claude.

---

## Entry 5 — 27 november 2026
 
### Prompt
 
> combineer die 2 (spaarsimulatie en doel) nu tot 1 script en vraag in het begin wat we willen doen in een menu: een spaarsimulatie of een doelberekening. Schrijf ook commentaarlijnen zodat het duidelijker is wat we aan het doen zijn. Maak aparte regels code voor het menu en steek dan de twee routines in 2 aparte functies: spaarsimulatie() en doelberekening() . Het menu kiest met if / elif / else welke functie het oproept. Leerstof: Leerstof: variabelen, datatypes, f-strings, `input()`, if/elif/else, lijsten, for-lussen, dictionaries, while-lussen en functies.
> Functies staan blijven best allemaal bovenaan staan.
 
### Antwoord
 
```python
# ---------------------------------------------------------
# FUNCTIES (alles staat bovenaan)
# ---------------------------------------------------------
 
def spaarsimulatie():
    """Toont per jaar het opgebouwde kapitaal (zonder rente)."""
    # Gegevens van de gebruiker opvragen
    startbedrag = float(input("Startbedrag (€): "))
    storting = float(input("Jaarlijkse storting (€): "))
    jaren = int(input("Aantal jaar: "))
 
    # Het kapitaal begint bij het startbedrag
    kapitaal = startbedrag
 
    # Titel en kolomkoppen van de tabel
    print(f"\n{'Jaar':<6}{'Kapitaal':>12}")
    print("-" * 18)
 
    # Elk jaar komt de storting erbij en wordt een tabelregel getoond
    for jaar in range(1, jaren + 1):
        kapitaal += storting
        print(f"{jaar:<6}{kapitaal:>12,.2f}")
 
 
def doelberekening():
    """Berekent na hoeveel jaar het doelbedrag bereikt is (met rente)."""
    # Gegevens van de gebruiker opvragen
    doel = float(input("Doelbedrag (€): "))
    startbedrag = float(input("Startbedrag (€): "))
    rente = float(input("Rente per jaar (%): "))
    storting = float(input("Jaarlijkse storting (€): "))
 
    # Het kapitaal begint bij het startbedrag
    kapitaal = startbedrag
 
    # Controle: is het doel al bereikt voor we beginnen?
    if kapitaal >= doel:
        print("Je doel is al bereikt, het duurt 0 jaar.")
    else:
        # Maximaal 1000 jaar doorrekenen, zodat het niet eindeloos blijft lopen
        for jaar in range(1, 1001):
            # Eerst komt de rente erbij, daarna de storting
            kapitaal = kapitaal * (1 + rente / 100) + storting
 
            # Doel bereikt? Dan tonen we het jaartal en stoppen we de lus
            if kapitaal >= doel:
                print(f"Je haalt je doel na {jaar} jaar (kapitaal: € {kapitaal:,.2f}).")
                break
        else:
            # Dit deel loopt enkel als de lus nooit met break gestopt is
            print("Dit doel haal je nooit.")
 
 
# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------
 
# Menu tonen
print("Wat wil je doen?")
print("1. Spaarsimulatie")
print("2. Doelberekening")
 
# Keuze van de gebruiker opvragen
keuze = input("Maak een keuze (1 of 2): ")
 
# Op basis van de keuze de juiste functie oproepen
if keuze == "1":
    spaarsimulatie()
elif keuze == "2":
    doelberekening()
else:
    print("Ongeldige keuze, kies 1 of 2.")
```
 
Uitleg:
 
- Beide functies staan bovenaan. De menucode staat helemaal onderaan, zodat Python de functies al kent wanneer ze worden opgeroepen.
- Het menu toont de opties, vraagt een keuze met `input()` en kiest met `if` / `elif` / `else` welke functie wordt opgeroepen. De `else` vangt een ongeldige keuze op.
- `spaarsimulatie()` is het eerste script (tabel per jaar, zonder rente). `doelberekening()` is het tweede (met rente, eerst rente en dan storting, maximaal 1000 jaar).
- Getest met: spaarsimulatie (1000 / 500 / 5 jaar), doelberekening (10000 / 1000 / 3% / 500 geeft 14 jaar en € 10.055,75), een onhaalbaar doel en een ongeldige keuze.

---

## Entry 4 — 27 november 2026

### Prompt

> ik ben een ai logboek aan het bijhouden: logboek.md. Vul dit steeds aan. De recentste dingen moeten bovenaan komen. Mijn prompts moeten er bij staan, en jouw antwoorden.

### Antwoord

Logboek aangemaakt als `logboek.md`, met de nieuwste entry bovenaan en per entry mijn prompt en antwoord. Bij het invullen controleerde ik het voorbeeld uit entry 3 en vond een fout (zie de correctie daar). Bij elke volgende vraag lever ik een bijgewerkt bestand.

---

## Entry 3 — 27 november 2026

### Prompt

> gelijkaardig script maken. input = doelbedrag dat ik wil sparen, startbedrag, rente, jaarlijkse storting die ik kan doen. output = hoeveel jaar duurt het eer ik dat bijeen heb (rekent jaar per jaar door tot doel bereikt is en zegt na hoeveel jaar dat is)
>
> elk jaar komt eerst de rente erbij en daarna je inleg. Het jaartal is altijd een heel jaar, dus als je doel halverwege een jaar bereikt wordt, telt het hele jaar mee.
>
> Een doel dat je nooit haalt (geen startkapitaal, geen rente en geen inleg): dan zegt het script "Dit doel haal je nooit". Het stopt na maximaal 1000 jaar, zodat het niet blijft rekenen.

### Antwoord

```python
doel = float(input("Doelbedrag (€): "))
startbedrag = float(input("Startbedrag (€): "))
rente = float(input("Rente per jaar (%): "))
storting = float(input("Jaarlijkse storting (€): "))

kapitaal = startbedrag

if kapitaal >= doel:
    print("Je doel is al bereikt, het duurt 0 jaar.")
else:
    for jaar in range(1, 1001):
        kapitaal = kapitaal * (1 + rente / 100) + storting
        if kapitaal >= doel:
            print(f"Je haalt je doel na {jaar} jaar (kapitaal: € {kapitaal:,.2f}).")
            break
    else:
        print("Dit doel haal je nooit.")
```

Voorbeeld (doel 10000, start 1000, rente 3%, storting 500), zoals oorspronkelijk gegeven:

```
Je haalt je doel na 15 jaar (kapitaal: € 10,350.33).
```

Uitleg:

- Elk jaar komt eerst de rente erbij (`kapitaal * (1 + rente / 100)`) en daarna de storting (`+ storting`).
- De `for`-lus loopt maximaal 1000 jaar. Zodra het doel bereikt is, stopt `break` de lus en toont het script het jaartal.
- De `else` hoort bij de `for` en wordt alleen uitgevoerd als de lus volledig is doorlopen zonder `break`, dus als het doel na 1000 jaar nog niet gehaald is.
- Het hele jaar telt mee: wordt het doel halverwege jaar 15 bereikt, dan staat er 15 jaar.

**Correctie (toegevoegd bij entry 4):** het voorbeeld hierboven was fout. Het script zelf klopt, maar de juiste uitkomst voor dit voorbeeld is:

```
Je haalt je doel na 14 jaar (kapitaal: € 10,055.75).
```

---

## Entry 2 — 27 november 2026

### Prompt

> wat betekenen de :<6 en :>12?

### Antwoord

Dat zijn opmaakinstructies binnen een f-string. Ze bepalen hoe breed een waarde wordt weergegeven en waar die in dat vak staat.

- `:<6` betekent: links uitgelijnd (`<`) in een vak van 6 tekens breed.
- `:>12` betekent: rechts uitgelijnd (`>`) in een vak van 12 tekens breed.

Ontbrekende ruimte wordt opgevuld met spaties:

```python
print(f"[{'Jaar':<6}]")      # [Jaar  ]
print(f"[{'Kapitaal':>12}]") # [    Kapitaal]
```

Daardoor staan de kolommen netjes onder elkaar.

In de bedragregel staat `:>12,.2f`, een uitbreiding:

- `>12`: rechts uitgelijnd, 12 tekens breed
- `,`: duizendtallen scheiden met een komma (1,500.00)
- `.2f`: 2 cijfers achter de komma, als kommagetal (float)

Er bestaat ook `^` voor gecentreerd, bijvoorbeeld `:^10`.

---

## Entry 1 — 27 november 2026

### Prompt

> input = startbedrag, jaarlijkse storting, aantal jaar. output is tabel met jaar + opgebouwd kapitaal. maak een python script
> Simpel, met input vragen en 1 for lus.

### Antwoord

```python
startbedrag = float(input("Startbedrag (€): "))
storting = float(input("Jaarlijkse storting (€): "))
jaren = int(input("Aantal jaar: "))

kapitaal = startbedrag

print(f"\n{'Jaar':<6}{'Kapitaal':>12}")
print("-" * 18)

for jaar in range(1, jaren + 1):
    kapitaal += storting
    print(f"{jaar:<6}{kapitaal:>12,.2f}")
```

Voorbeeld (startbedrag 1000, storting 500, 5 jaar):

```
Jaar      Kapitaal
------------------
1         1,500.00
2         2,000.00
3         2,500.00
4         3,000.00
5         3,500.00
```

De storting wordt aan het einde van elk jaar bijgeteld. Er zit geen rente in, omdat die niet als input genoemd werd. Wil je die erbij, voeg dan een vierde input toe en vervang de rekenregel door `kapitaal = kapitaal * (1 + rente / 100) + storting`.