# AI-logboek

> Recentste entry bovenaan. Elke entry bevat mijn prompt en het antwoord van Claude.

---
 
## Entry 10 — 27 november 2026
 
### Prompt
 
> Voor de maandelijkse afbetaling a van een lening gebruik je deze formule, met K het geleende bedrag, i de maandrente (jaarrente / 12) en n het aantal maanden:
>
> ```
> a = K · i / (1 − (1 + i)^(−n))
> ```
>
> De nieuwe optie:
> Een lening berekenen: maandelijkse afbetaling, totaal terug te betalen bedrag en totale interestkost.
> Kan je mij hiermee helpen?
 
### Antwoord
 
Ja, de lening zit erin. De rest van het script blijft gelijk, dus hieronder staan de stukken die veranderd of nieuw zijn.
 
**1. `kies_rente()` krijgt een extra parameter**, zodat dezelfde functie de spaarrente (sparen) of de leenrente (lenen) kan teruggeven:
 
```python
def kies_rente(banken, soort):
    """Laat de gebruiker een bank kiezen of een eigen rente invullen.
    soort is "spaarrente" of "leenrente".
    Geeft de gekozen rente terug als fractie (0.02 betekent 2%)."""
    namen = list(banken.keys())
    eigen = len(namen) + 1          # het laatste nummer is "eigen rente"
 
    while True:
        # Keuzemenu tonen: eerst de banken, dan de eigen rente
        print(f"\nKies de {soort}:")
        for nummer in range(len(namen)):
            naam = namen[nummer]
            spaar = banken[naam]["spaarrente"] * 100
            leen = banken[naam]["leenrente"] * 100
            print(f"{nummer + 1}. {naam} (spaarrente {spaar:.1f}%, leenrente {leen:.1f}%)")
        print(f"{eigen}. Eigen rente invullen")
 
        keuze = input(f"Maak een keuze (1-{eigen}): ").strip()
 
        try:
            nummer = int(keuze)
 
            if 1 <= nummer <= len(namen):
                # Een bank gekozen: de gevraagde rente uit de dictionary halen
                return banken[namen[nummer - 1]][soort]
            elif nummer == eigen:
                # Eigen rente in procent invullen en omzetten naar een fractie
                return vraag_getal("Eigen rente per jaar (%): ") / 100
        except ValueError:
            # Lege invoer of tekst: we vallen hier terecht
            pass
 
        print(f"Ongeldige keuze, kies een nummer van 1 tot {eigen}.")
```
 
In optie 1 en 2 roep je nu `kies_rente(banken, "spaarrente")` op.
 
**2. Nieuwe functie `lening()`** (zet ze bij de andere functies, vóór het menu):
 
```python
def lening(bedrag, jaarrente, maanden):
    """Berekent een lening met vaste maandelijkse afbetaling.
    De jaarrente is een fractie (0.06 betekent 6%).
    Geeft (maandelijkse afbetaling, totaal terug te betalen, totale interestkost) terug."""
    # De maandrente is de jaarrente gedeeld door 12
    i = jaarrente / 12
 
    if i == 0:
        # Zonder rente kan de formule niet (delen door 0): gewoon gelijk verdelen
        afbetaling = bedrag / maanden
    else:
        # a = K * i / (1 - (1 + i)^(-n))
        afbetaling = bedrag * i / (1 - (1 + i) ** (-maanden))
 
    totaal = afbetaling * maanden
    interest = totaal - bedrag
 
    return afbetaling, totaal, interest
```
 
**3. Menu**: voeg `print("4. Een lening berekenen")` toe, pas de vraag aan naar `"Maak een keuze (1, 2, 3 of 4): "` en voeg dit blok toe vóór de laatste `else`:
 
```python
    elif keuze == "4":
        # Gegevens opvragen
        bedrag = vraag_getal("Geleend bedrag (€): ")
        jaarrente = kies_rente(banken, "leenrente")
        jaren = vraag_jaren("Looptijd in jaar: ")
 
        # De formule rekent in maanden
        maanden = jaren * 12
 
        # Functie oproepen en de drie resultaten bewaren
        afbetaling, totaal, interest = lening(bedrag, jaarrente, maanden)
 
        # Resultaat tonen
        print(f"\nGebruikte leenrente: {jaarrente * 100:.2f}% per jaar")
        print(f"Looptijd: {maanden} maanden")
        print(f"Maandelijkse afbetaling:  € {afbetaling:,.2f}")
        print(f"Totaal terug te betalen:  € {totaal:,.2f}")
        print(f"Totale interestkost:      € {interest:,.2f}")
 
    else:
        print("Ongeldige keuze, kies 1, 2, 3 of 4.")
```
 
Een paar dingen die ik bewust zo gedaan heb:
 
- **Rente 0%:** de formule deelt dan door `1 − 1 = 0` en het programma zou crashen. Daarom staat er een `if i == 0:` die het bedrag gewoon gelijk verdeelt.
- **Looptijd in jaar:** ik vraag de looptijd in jaar en reken het om met `jaren * 12`, zodat ik `vraag_jaren()` kan hergebruiken. Wil je looptijden in maanden toelaten (bijvoorbeeld 18 maanden), dan heb je een tweede variant van die vraagfunctie nodig.
- **Leenrente:** voor de lening gebruikt het programma de leenrente van de bank, niet de spaarrente.
 
Getest met 10.000 over 5 jaar bij Bank Zuid (6%): € 193,33 per maand, € 11.599,68 in totaal en € 1.599,68 interest. Dat komt overeen met een aparte berekening met de formule. Met 0% rente geeft 12.000 over 2 jaar € 500,00 per maand.

---
 
## Entry 9 — 27 november 2026
 
### Prompt
 
> Ik heb de foutberekening aangepast, aangezien ik "nan" of "inf" niet ken. Ik heb er dit van gemaakt bij de vraag getal functie:
>
> ```python
> if getal >= 0: # Geldig: niet negatief
>                 return getal
>             else:
>                 print("Het getal mag niet negatief zijn.")
>         except ValueError:
>             # Bij lege invoer of tekst
>             print("Geef een geldig bedrag in! (Bv. 100 of 2,50)")
> ```
>
> en bij de vraag jaren functie:
>
> ```python
> if jaren >= 1: # Geldig: minstens 1 jaar
>                 return jaren
>             else:
>                 print("Het getal mag niet negatief zijn.")
>         except ValueError:
>             print("Geef een geldig aantal jaar in! (Bv. 5)")
> ```
>
> Startgegevens heb ik wel gewoon bovenaan laten staan, dat is ok volgens mij.
>
>
> Ik moet nu deze optie toevoegen:
>
> Alle banken vergelijken: eindkapitaal na n jaar per bank en de beste bank. Kun je hiermee helpen?
 
### Antwoord
 

```python
def vergelijk_banken(banken, startbedrag, storting, jaren):
    """Berekent het eindkapitaal per bank (met de spaarrente van die bank).
    Geeft (dictionary met eindkapitaal per bank, naam van de beste bank) terug."""
    eindkapitalen = {}
    beste_bank = None
 
    for naam in banken:
        # De spaarsimulatie hergebruiken: het laatste element is het eindkapitaal
        kapitalen = spaarsimulatie(startbedrag, banken[naam]["spaarrente"], storting, jaren)
        eindkapitalen[naam] = kapitalen[-1]
 
        # Is dit de eerste bank of beter dan de beste tot nu toe?
        if beste_bank is None or eindkapitalen[naam] > eindkapitalen[beste_bank]:
            beste_bank = naam
 
    return eindkapitalen, beste_bank
 
 
# ---------------------------------------------------------
# MENU (hoofdprogramma)
# ---------------------------------------------------------
 
doorgaan = True
 
# Het menu blijft terugkomen zolang de gebruiker nog iets wil uitvoeren
while doorgaan:
    # Menu tonen
    print("\nWat wil je doen?")
    print("1. Spaarsimulatie")
    print("2. Doelberekening")
    print("3. Alle banken vergelijken")
 
    # Keuze van de gebruiker opvragen
    keuze = input("Maak een keuze (1, 2 of 3): ").strip()

 
    if keuze == "3":
        # Gegevens opvragen (de rente komt uit de banken zelf)
        startbedrag = vraag_getal("Startbedrag (€): ")
        storting = vraag_getal("Jaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")
 
        # Functie oproepen en beide resultaten bewaren
        eindkapitalen, beste_bank = vergelijk_banken(banken, startbedrag, storting, jaren)
 
        # Tabel tonen
        print(f"\nVergelijking na {jaren} jaar")
        print(f"{'Bank':<12}{'Spaarrente':>12}{'Eindkapitaal':>16}")
        print("-" * 40)
        for naam in eindkapitalen:
            rente = banken[naam]["spaarrente"] * 100
            print(f"{naam:<12}{rente:>11.1f}%{eindkapitalen[naam]:>16,.2f}")
 
        # Beste bank tonen
        print(f"\nBeste bank: {beste_bank} (eindkapitaal € {eindkapitalen[beste_bank]:,.2f})")
 
    else:
        print("Ongeldige keuze, kies 1, 2 of 3.")
 
    # Vragen of de gebruiker nog iets wil uitvoeren
    doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
 
print("Tot ziens!")
```
 
Uitleg:
 
- **Startgegevens bovenaan:** dat is prima. De dictionary `banken` is een vaste gegevensset en hoort dus vooraan, de functies volgen daarna. Het werkt omdat Python de dictionary al kent wanneer het menu onderaan loopt.
- **Jouw aanpassing van `vraag_getal()` en `vraag_jaren()`:** 
De foutmeldingen staan in het `if/else` en in de `except`, wat duidelijker is. Zonder `nan` en `inf` blijft `getal >= 0` genoeg voor gewone invoer.
- **Nieuwe functie `vergelijk_banken(banken, startbedrag, storting, jaren)`:** hergebruikt `spaarsimulatie()` per bank met de spaarrente van die bank, neemt het laatste element van de lijst als eindkapitaal en houdt de beste bank bij. Ze geeft `(eindkapitalen, beste_bank)` terug, een dictionary en een naam.
- **Menu-optie 3:** vraagt startbedrag, storting en aantal jaar (de rente komt uit de banken zelf), toont een tabel per bank en daarna de beste bank.
- Getest met 1000 / 500 / 10 jaar: Bank Zuid wint met € 6.881,78 (Noord € 6.693,85, Oost € 6.511,90). Ook de foutieve invoer werd getest.

# Opmerking:
Ik heb aan verschillende prints een nieuwe regel \n toegevoegd, om de terminal overzichtelijker te maken.

---
 
## Entry 8 — 27 november 2026
 
### Prompt
 
> Ipv rente in te vullen moet de gebruiker kunnen kiezen uit een van de drie banken, behoud wel de mogelijkheid om je eigen rente in procent in te vullen.  startgegevens: 3 banken met gegeven spaar- en leenrente.
>
> ```python
> Startgegevens:
> banken = {
>     "Bank Noord": {"spaarrente": 0.020, "leenrente": 0.055},
>     "Bank Zuid":  {"spaarrente": 0.025, "leenrente": 0.060},
>     "Bank Oost":  {"spaarrente": 0.015, "leenrente": 0.045},
> }
> ```
>
> De volgende stap is alle banken met elkaar te vergelijken, waarbij je het eindkapitaal na n jaar per bank en de beste bank laat zien, maar wacht hiermee!!
 
### Antwoord
 
```python
# ---------------------------------------------------------
# FUNCTIES (alles staat bovenaan)
# ---------------------------------------------------------
 
def vraag_getal(vraag):
    """Vraagt een bedrag of percentage en blijft vragen tot het geldig is."""
    while True:
        # Spaties weg en komma omzetten naar punt (1500,50 wordt 1500.50)
        tekst = input(vraag).strip().replace(",", ".")
 
        try:
            # Proberen om de tekst om te zetten naar een kommagetal
            getal = float(tekst)
 
            # Geldig = niet negatief (en geen "nan" of "inf")
            if 0 <= getal < float("inf"):
                return getal
        except ValueError:
            # Lege invoer of tekst: we vallen hier terecht
            pass
 
        print("Geef een geldig bedrag in (bijvoorbeeld 1500 of 1500,50).")
 
 
def vraag_jaren(vraag):
    """Vraagt een aantal jaar (heel getal, minstens 1) en blijft vragen tot het geldig is."""
    while True:
        tekst = input(vraag).strip()
 
        try:
            # Proberen om de tekst om te zetten naar een heel getal
            jaren = int(tekst)
 
            # Geldig = minstens 1 jaar
            if jaren >= 1:
                return jaren
        except ValueError:
            # Lege invoer, tekst of kommagetal: we vallen hier terecht
            pass
 
        print("Geef een geldig aantal jaar in (een heel getal vanaf 1).")
 
 
def kies_rente(banken):
    """Laat de gebruiker een bank kiezen of een eigen rente invullen.
    Geeft de spaarrente terug als fractie (0.02 betekent 2%)."""
    namen = list(banken.keys())
    eigen = len(namen) + 1          # het laatste nummer is "eigen rente"
 
    while True:
        # Keuzemenu tonen: eerst de banken, dan de eigen rente
        print("\nKies een rente:")
        for nummer in range(len(namen)):
            naam = namen[nummer]
            spaar = banken[naam]["spaarrente"] * 100
            leen = banken[naam]["leenrente"] * 100
            print(f"{nummer + 1}. {naam} (spaarrente {spaar:.1f}%, leenrente {leen:.1f}%)")
        print(f"{eigen}. Eigen rente invullen")
 
        keuze = input(f"Maak een keuze (1-{eigen}): ").strip()
 
        try:
            nummer = int(keuze)
 
            if 1 <= nummer <= len(namen):
                # Een bank gekozen: de spaarrente uit de dictionary halen
                return banken[namen[nummer - 1]]["spaarrente"]
            elif nummer == eigen:
                # Eigen rente in procent invullen en omzetten naar een fractie
                return vraag_getal("Eigen rente per jaar (%): ") / 100
        except ValueError:
            # Lege invoer of tekst: we vallen hier terecht
            pass
 
        print(f"Ongeldige keuze, kies een nummer van 1 tot {eigen}.")
 
 
def vraag_ja_nee(vraag):
    """Vraagt ja of nee. Geeft True terug bij ja en False bij nee."""
    while True:
        antwoord = input(vraag).strip().lower()
 
        if antwoord == "ja":
            return True
        elif antwoord == "nee":
            return False
 
        print("Antwoord met ja of nee.")
 
 
def spaarsimulatie(startbedrag, rente, storting, jaren):
    """Geeft een lijst terug met het kapitaal op het einde van elk jaar.
    De rente is een fractie (0.02 betekent 2%)."""
    kapitaal = startbedrag
    kapitalen = []
 
    for jaar in range(1, jaren + 1):
        # Eerst komt de rente erbij, daarna de storting
        kapitaal = kapitaal * (1 + rente) + storting
        kapitalen.append(kapitaal)
 
    return kapitalen
 
 
def doelberekening(doel, startbedrag, rente, storting):
    """Geeft (aantal jaar, kapitaal) terug. Het aantal jaar is None als het doel nooit gehaald wordt.
    De rente is een fractie (0.02 betekent 2%)."""
    kapitaal = startbedrag
 
    # Is het doel al bereikt voor we beginnen?
    if kapitaal >= doel:
        return 0, kapitaal
 
    # Maximaal 1000 jaar doorrekenen, zodat het niet eindeloos blijft lopen
    for jaar in range(1, 1001):
        # Eerst komt de rente erbij, daarna de storting
        kapitaal = kapitaal * (1 + rente) + storting
 
        # Doel bereikt? Dan geven we het jaartal en het kapitaal terug
        if kapitaal >= doel:
            return jaar, kapitaal
 
    # De lus is volledig doorlopen: het doel wordt niet gehaald
    return None, kapitaal
 
 
# ---------------------------------------------------------
# STARTGEGEVENS
# ---------------------------------------------------------
 
# Rentes als fractie: 0.020 betekent 2,0%
banken = {
    "Bank Noord": {"spaarrente": 0.020, "leenrente": 0.055},
    "Bank Zuid":  {"spaarrente": 0.025, "leenrente": 0.060},
    "Bank Oost":  {"spaarrente": 0.015, "leenrente": 0.045},
}
 
# ---------------------------------------------------------
# MENU (hoofdprogramma)
# ---------------------------------------------------------
 
doorgaan = True
 
# Het menu blijft terugkomen zolang de gebruiker nog iets wil uitvoeren
while doorgaan:
    # Menu tonen
    print("\nWat wil je doen?")
    print("1. Spaarsimulatie")
    print("2. Doelberekening")
 
    # Keuze van de gebruiker opvragen
    keuze = input("Maak een keuze (1 of 2): ").strip()
 
    # Op basis van de keuze de juiste functie oproepen
    if keuze == "1":
        # Gegevens opvragen
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = kies_rente(banken)
        storting = vraag_getal("Jaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")
 
        # Functie oproepen en het resultaat (een lijst) bewaren
        kapitalen = spaarsimulatie(startbedrag, rente, storting, jaren)
 
        # Tabel tonen
        print(f"\nGebruikte spaarrente: {rente * 100:.2f}%")
        print(f"\n{'Jaar':<6}{'Kapitaal':>14}")
        print("-" * 20)
        for jaar in range(1, jaren + 1):
            print(f"{jaar:<6}{kapitalen[jaar - 1]:>14,.2f}")
 
    elif keuze == "2":
        # Gegevens opvragen
        doel = vraag_getal("Doelbedrag (€): ")
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = kies_rente(banken)
        storting = vraag_getal("Jaarlijkse storting (€): ")
 
        # Functie oproepen en beide resultaten bewaren
        jaren, kapitaal = doelberekening(doel, startbedrag, rente, storting)
 
        # Resultaat tonen
        print(f"\nGebruikte spaarrente: {rente * 100:.2f}%")
        if jaren is None:
            print("Dit doel haal je nooit.")
        elif jaren == 0:
            print("Je doel is al bereikt, het duurt 0 jaar.")
        else:
            print(f"Je haalt je doel na {jaren} jaar (kapitaal: € {kapitaal:,.2f}).")
 
    else:
        print("Ongeldige keuze, kies 1 of 2.")
 
    # Vragen of de gebruiker nog iets wil uitvoeren
    doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
 
print("Tot ziens!")
```
 
Uitleg:
 
- **Banken als dictionary:** `banken` staat onder het kopje STARTGEGEVENS, vlak voor het menu, zodat alle functies bovenaan blijven staan. De rentes zijn fracties (`0.020` is 2,0%).
- **Nieuwe functie `kies_rente(banken)`:** toont de drie banken met spaar- en leenrente en als vierde keuze "Eigen rente invullen". De functie geeft de spaarrente terug als fractie. Bij een eigen rente vraagt ze het percentage via `vraag_getal()` (komma wordt dus ook omgezet) en deelt door 100. Ongeldige keuzes worden herhaald.
- **Rente is nu een fractie:** `spaarsimulatie()` en `doelberekening()` rekenen met `kapitaal * (1 + rente)` in plaats van `rente / 100`. Het hoofdprogramma toont de gebruikte spaarrente boven het resultaat.
- **Leenrente:** staat in het keuzemenu ter info, maar wordt nog niet in een berekening gebruikt.
- **Bankvergelijking:** nog niet gemaakt, zoals gevraagd.
- Getest met bank Zuid in de simulatie (jaar 1: € 1.525,00), een eigen rente van 3,5% in de doelberekening (14 jaar) en foute keuzes (leeg, `9`, tekst).

# Fout die ik zelf heb opgelost --> Claude schreef:
"if 0 <= getal < float("inf"):
                return getal
        except ValueError:
            pass
        print("Geef een geldig bedrag in (bijvoorbeeld 1500 of 1500,50).")"

Die had ik vereenvoudigd, en daardoor kwam er geen foutmelding bij een negatief getal in vraag_getal en vraag_jaren. Ik heb een else onder de return getal bijgevoegd:
else:
    print("Het getal mag niet negatief zijn.")

Ook heb ik de rente, al gedeeld bij de input in plaats van bij de formule. Zo wordt de formule korter en makkelijker leesbaar en moet je niet bij elke keer dat je de rente gebruikt opnieuw delen door 100.

    
 
---
 
## Entry 7 — 27 november 2026
 
### Prompt
 
> try/except mag wel!
 
### Antwoord
 
```python
# ---------------------------------------------------------
# FUNCTIES (alles staat bovenaan)
# ---------------------------------------------------------
 
def vraag_getal(vraag):
    """Vraagt een bedrag of percentage en blijft vragen tot het geldig is."""
    while True:
        # Spaties weg en komma omzetten naar punt (1500,50 wordt 1500.50)
        tekst = input(vraag).strip().replace(",", ".")
 
        try:
            # Proberen om de tekst om te zetten naar een kommagetal
            getal = float(tekst)
 
            # Geldig = niet negatief (en geen "nan" of "inf")
            if 0 <= getal < float("inf"):
                return getal
        except ValueError:
            # Lege invoer of tekst: we vallen hier terecht
            pass
 
        print("Geef een geldig bedrag in (bijvoorbeeld 1500 of 1500,50).")
 
 
def vraag_jaren(vraag):
    """Vraagt een aantal jaar (heel getal, minstens 1) en blijft vragen tot het geldig is."""
    while True:
        tekst = input(vraag).strip()
 
        try:
            # Proberen om de tekst om te zetten naar een heel getal
            jaren = int(tekst)
 
            # Geldig = minstens 1 jaar
            if jaren >= 1:
                return jaren
        except ValueError:
            # Lege invoer, tekst of kommagetal: we vallen hier terecht
            pass
 
        print("Geef een geldig aantal jaar in (een heel getal vanaf 1).")
 
 
def vraag_ja_nee(vraag):
    """Vraagt ja of nee. Geeft True terug bij ja en False bij nee."""
    while True:
        antwoord = input(vraag).strip().lower()
 
        if antwoord == "ja":
            return True
        elif antwoord == "nee":
            return False
 
        print("Antwoord met ja of nee.")
 
 
def spaarsimulatie(startbedrag, rente, storting, jaren):
    """Geeft een lijst terug met het kapitaal op het einde van elk jaar."""
    kapitaal = startbedrag
    kapitalen = []
 
    for jaar in range(1, jaren + 1):
        # Eerst komt de rente erbij, daarna de storting
        kapitaal = kapitaal * (1 + rente / 100) + storting
        kapitalen.append(kapitaal)
 
    return kapitalen
 
 
def doelberekening(doel, startbedrag, rente, storting):
    """Geeft (aantal jaar, kapitaal) terug. Het aantal jaar is None als het doel nooit gehaald wordt."""
    kapitaal = startbedrag
 
    # Is het doel al bereikt voor we beginnen?
    if kapitaal >= doel:
        return 0, kapitaal
 
    # Maximaal 1000 jaar doorrekenen, zodat het niet eindeloos blijft lopen
    for jaar in range(1, 1001):
        # Eerst komt de rente erbij, daarna de storting
        kapitaal = kapitaal * (1 + rente / 100) + storting
 
        # Doel bereikt? Dan geven we het jaartal en het kapitaal terug
        if kapitaal >= doel:
            return jaar, kapitaal
 
    # De lus is volledig doorlopen: het doel wordt niet gehaald
    return None, kapitaal
 
 
# ---------------------------------------------------------
# MENU (hoofdprogramma)
# ---------------------------------------------------------
 
doorgaan = True
 
# Het menu blijft terugkomen zolang de gebruiker nog iets wil uitvoeren
while doorgaan:
    # Menu tonen
    print("\nWat wil je doen?")
    print("1. Spaarsimulatie")
    print("2. Doelberekening")
 
    # Keuze van de gebruiker opvragen
    keuze = input("Maak een keuze (1 of 2): ").strip()
 
    # Op basis van de keuze de juiste functie oproepen
    if keuze == "1":
        # Gegevens opvragen
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = vraag_getal("Rente per jaar (%): ")
        storting = vraag_getal("Jaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")
 
        # Functie oproepen en het resultaat (een lijst) bewaren
        kapitalen = spaarsimulatie(startbedrag, rente, storting, jaren)
 
        # Tabel tonen
        print(f"\n{'Jaar':<6}{'Kapitaal':>14}")
        print("-" * 20)
        for jaar in range(1, jaren + 1):
            print(f"{jaar:<6}{kapitalen[jaar - 1]:>14,.2f}")
 
    elif keuze == "2":
        # Gegevens opvragen
        doel = vraag_getal("Doelbedrag (€): ")
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = vraag_getal("Rente per jaar (%): ")
        storting = vraag_getal("Jaarlijkse storting (€): ")
 
        # Functie oproepen en beide resultaten bewaren
        jaren, kapitaal = doelberekening(doel, startbedrag, rente, storting)
 
        # Resultaat tonen
        if jaren is None:
            print("Dit doel haal je nooit.")
        elif jaren == 0:
            print("Je doel is al bereikt, het duurt 0 jaar.")
        else:
            print(f"Je haalt je doel na {jaren} jaar (kapitaal: € {kapitaal:,.2f}).")
 
    else:
        print("Ongeldige keuze, kies 1 of 2.")
 
    # Vragen of de gebruiker nog iets wil uitvoeren
    doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
 
print("Tot ziens!")
```
 
Uitleg:
 
- **Wat veranderd is:** enkel `vraag_getal()` en `vraag_jaren()`. De rest van het script is gelijk gebleven.
- **try/except:** `float(tekst)` en `int(tekst)` worden eerst geprobeerd. Lukt de omzetting niet (lege invoer, tekst, of een kommagetal bij het aantal jaar), dan geeft Python een `ValueError`. Die vangt `except ValueError:` op en de vraag wordt herhaald.
- **Extra controles:** `0 <= getal < float("inf")` weigert negatieve bedragen en de speciale waarden `nan` en `inf`, want `float()` accepteert die wel zonder fout. Bij het aantal jaar wordt `jaren >= 1` gecontroleerd.
- Getest met lege invoer, tekst, negatieve getallen, `nan`, `inf`, komma's en een kommagetal bij het aantal jaar.
---
 
## Entry 6 — 27 november 2026
 
### Prompt
 
> (de spaarsimulatie heb ik ook met rente gedaan). ik wil ook dat als iemand een komma invult bij het bedrag, dat hij dat automatisch naar een punt omzet. En als hij geen bedrag heeft ingevuld, dat hij een geldig bedrag moet ingeven. Ook na de uitvoering van 1 optie uit het menu, moet hij vragen of je nog iets wilt uitvoeren of niet.  Ik wil trouwens dat de functies met een return werken en parameters.
 
### Antwoord
 
```python
# ---------------------------------------------------------
# FUNCTIES (alles staat bovenaan)
# ---------------------------------------------------------
 
def vraag_getal(vraag):
    """Vraagt een bedrag of percentage en blijft vragen tot het geldig is."""
    while True:
        # Spaties weg en komma omzetten naar punt (1500,50 wordt 1500.50)
        tekst = input(vraag).strip().replace(",", ".")
 
        # Geldig = enkel cijfers, met hoogstens 1 punt
        if tekst.replace(".", "", 1).isdigit():
            return float(tekst)
 
        print("Geef een geldig bedrag in (bijvoorbeeld 1500 of 1500,50).")
 
 
def vraag_jaren(vraag):
    """Vraagt een aantal jaar (heel getal, minstens 1) en blijft vragen tot het geldig is."""
    while True:
        tekst = input(vraag).strip()
 
        # Geldig = enkel cijfers en minstens 1
        if tekst.isdigit() and int(tekst) >= 1:
            return int(tekst)
 
        print("Geef een geldig aantal jaar in (een heel getal vanaf 1).")
 
 
def vraag_ja_nee(vraag):
    """Vraagt ja of nee. Geeft True terug bij ja en False bij nee."""
    while True:
        antwoord = input(vraag).strip().lower()
 
        if antwoord == "ja":
            return True
        elif antwoord == "nee":
            return False
 
        print("Antwoord met ja of nee.")
 
 
def spaarsimulatie(startbedrag, rente, storting, jaren):
    """Geeft een lijst terug met het kapitaal op het einde van elk jaar."""
    kapitaal = startbedrag
    kapitalen = []
 
    for jaar in range(1, jaren + 1):
        # Eerst komt de rente erbij, daarna de storting
        kapitaal = kapitaal * (1 + rente / 100) + storting
        kapitalen.append(kapitaal)
 
    return kapitalen
 
 
def doelberekening(doel, startbedrag, rente, storting):
    """Geeft (aantal jaar, kapitaal) terug. Het aantal jaar is None als het doel nooit gehaald wordt."""
    kapitaal = startbedrag
 
    # Is het doel al bereikt voor we beginnen?
    if kapitaal >= doel:
        return 0, kapitaal
 
    # Maximaal 1000 jaar doorrekenen, zodat het niet eindeloos blijft lopen
    for jaar in range(1, 1001):
        # Eerst komt de rente erbij, daarna de storting
        kapitaal = kapitaal * (1 + rente / 100) + storting
 
        # Doel bereikt? Dan geven we het jaartal en het kapitaal terug
        if kapitaal >= doel:
            return jaar, kapitaal
 
    # De lus is volledig doorlopen: het doel wordt niet gehaald
    return None, kapitaal
 
 
# ---------------------------------------------------------
# MENU (hoofdprogramma)
# ---------------------------------------------------------
 
doorgaan = True
 
# Het menu blijft terugkomen zolang de gebruiker nog iets wil uitvoeren
while doorgaan:
    # Menu tonen
    print("\nWat wil je doen?")
    print("1. Spaarsimulatie")
    print("2. Doelberekening")
 
    # Keuze van de gebruiker opvragen
    keuze = input("Maak een keuze (1 of 2): ").strip()
 
    # Op basis van de keuze de juiste functie oproepen
    if keuze == "1":
        # Gegevens opvragen
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = vraag_getal("Rente per jaar (%): ")
        storting = vraag_getal("Jaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")
 
        # Functie oproepen en het resultaat (een lijst) bewaren
        kapitalen = spaarsimulatie(startbedrag, rente, storting, jaren)
 
        # Tabel tonen
        print(f"\n{'Jaar':<6}{'Kapitaal':>14}")
        print("-" * 20)
        for jaar in range(1, jaren + 1):
            print(f"{jaar:<6}{kapitalen[jaar - 1]:>14,.2f}")
 
    elif keuze == "2":
        # Gegevens opvragen
        doel = vraag_getal("Doelbedrag (€): ")
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = vraag_getal("Rente per jaar (%): ")
        storting = vraag_getal("Jaarlijkse storting (€): ")
 
        # Functie oproepen en beide resultaten bewaren
        jaren, kapitaal = doelberekening(doel, startbedrag, rente, storting)
 
        # Resultaat tonen
        if jaren is None:
            print("Dit doel haal je nooit.")
        elif jaren == 0:
            print("Je doel is al bereikt, het duurt 0 jaar.")
        else:
            print(f"Je haalt je doel na {jaren} jaar (kapitaal: € {kapitaal:,.2f}).")
 
    else:
        print("Ongeldige keuze, kies 1 of 2.")
 
    # Vragen of de gebruiker nog iets wil uitvoeren
    doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
 
print("Tot ziens!")
```
 
Uitleg:
 
- **Rente in de spaarsimulatie:** `spaarsimulatie()` rekent nu ook met rente (eerst rente, dan storting), net als `doelberekening()`.
- **Komma naar punt:** `vraag_getal()` doet `.replace(",", ".")`, zodat `1500,50` wordt omgezet naar `1500.50`.
- **Geldig bedrag afdwingen:** een `while True`-lus blijft vragen tot de invoer enkel uit cijfers bestaat (met hoogstens 1 punt). Een lege invoer of tekst wordt dus geweigerd. Negatieve bedragen worden ook geweigerd. `vraag_jaren()` doet hetzelfde voor het aantal jaar (heel getal, minstens 1).
- **Opnieuw vragen:** het hele menu zit in een `while doorgaan:`-lus. Na elke keuze vraagt `vraag_ja_nee()` of je nog iets wil uitvoeren.
- **Parameters en return:** de berekeningsfuncties tonen zelf niets meer. `spaarsimulatie()` krijgt vier parameters en geeft een lijst terug, `doelberekening()` krijgt vier parameters en geeft `(jaar, kapitaal)` terug, met `None` als het doel nooit gehaald wordt. Het hoofdprogramma toont het resultaat.
- Getest met komma's, lege en foute invoer, meerdere rondes, een onhaalbaar doel en een ongeldige menukeuze.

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