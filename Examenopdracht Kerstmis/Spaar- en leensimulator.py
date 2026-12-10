# Opdracht: 
# Programma dat spaarrekeningen en leningen van verschillende banken vergelijkt. 
# De rente is samengesteld: elk jaar krijg je ook rente op de rente.

# STARTGEGEVENS
# Rentes in % zijn al gedeeld door 100
banken = {
    "Bank Noord": {"spaarrente": 0.020, "leenrente": 0.055},
    "Bank Zuid":  {"spaarrente": 0.025, "leenrente": 0.060},
    "Bank Oost":  {"spaarrente": 0.015, "leenrente": 0.045},
}

# FUNCTIES

def vraag_getal(vraag):
    """Functie die een bedrag of percentage vraagt en blijft vragen tot het geldig is"""
    while True:
        # Spaties weg, komma --> punt
        tekst = input(vraag).strip().replace(",", ".") # Vraagt input en steekt die in "tekst"
        try: 
            getal = float(tekst) # Tekst omzetten naar kommagetal indien mogelijk
            if getal >= 0: # Geldig: niet negatief
                return getal
            else:
                print("Het getal mag niet negatief zijn.")
        except ValueError:
            # Bij lege invoer of tekst
            print("Geef een geldig bedrag in! (Bv. 100 of 2,50)")

def vraag_jaren(vraag):
    """Vraagt een aantal jaar: is geheel getal, min. 1 en blijft vragen tot geldig."""
    while True:
        tekst = input(vraag).strip() # Vraagt input opgeslagen in "tekst"
        try:
            jaren = int(tekst) # Omzetten naar geheel getal
            if jaren >= 1: # Geldig: minstens 1 jaar
                return jaren
            else:
                print("Het aantal jaar moet minstens 1 zijn!")
        except ValueError:
            print("Geef een geldig aantal jaar in! (Bv. 5)")

def vraag_ja_nee(vraag):
    """Ja --> True, Nee --> False"""
    while True:
        antwoord = input(vraag).strip().lower() # Stelt de vraag en slaat antwoord op
        if antwoord == "ja":
            return True
        elif antwoord == "nee":
            return False
        print("Antwoord met ja of nee.") # Bij een ander antwoord

def vraag_banknaam(banken):
    """Vraagt naam van nieuwe bank. Je hebt de parameter 'banken' hiervoor nodig."""
    while True:
        naam = input("\nNaam van de nieuwe bank: ").strip()
        # Bestaat er al een bank met deze naam? (hoofdletters mnu)
        bestaat = False
        for bestaande in banken:
            if bestaande.lower() == naam.lower(): # Als de bank uit banken gelijk is aan de ingevulde naam, bestaat de bank al.
                bestaat = True

        if naam == "":
            print("De naam mag niet leeg zijn.")
        elif bestaat:
            print("Er bestaat al een bank met die naam.")
        else: 
            return naam # Naam is geaccepteerd :)

def kies_rente(banken, soort):
    """Functie die een bank laat kiezen of een eigen rente invullen. 
    Geeft de spaarrente terug als fractie (0.02 betekent 2%)
    Soort betekent soort rente, spaarrente of leenrente."""
    namen = list(banken.keys()) # Zet de sleutelwaarden van de dictionary 'banken' om in een lijst.
    eigen_rente = len(namen) + 1 # Het laatste nummer, om je eigen rente in te voeren, is 1 hoger dan het aantal banken.
    
    while True:
        # Keuzemenu tonen! (eerst banken, dan eigen rente)
        print(f"\nKies de {soort}:") # Spaarrente of leenrente
        for nummer in range(len(namen)): # Steeds volgende nummer tot de lengte van 'namen'
            naam = namen[nummer] # De naam van de bank komt overeen met de juiste index in de lijst
            spaarrente = banken[naam]["spaarrente"] * 100 # De juiste spaarrente die overeenkomt met de naam van de bank
            leenrente = banken[naam]["leenrente"] * 100 # De juiste leenrente die overeenkomt met de naam van de bank
            print(f"{nummer + 1}. {naam} (spaarrente {spaarrente:.2f} %, leenrente {leenrente:.2f} %)") # + 1, want index begint anders bij 0. Rente op 0,01.
        print(f"{eigen_rente}. Eigen rente invullen") # Laatste cijfer

        keuze = input(f"Maak een keuze (1 - {eigen_rente}): ").strip()

        try: # Proberen of er een nummer is ingevuld
            nummer = int(keuze) # Omzetten naar geheel getal indien mogelijk
            
            if 1 <= nummer <= len(namen): # Als input tussen 1 en aantal banken ligt
                # Er is dus een bank gekozen: spaarrente uit dictionary halen
                return banken[namen[nummer - 1]][soort] # Pakt de juiste spaarrente van de juiste bank (- 1 zodat index klopt)
            elif nummer == eigen_rente: # Als je voor eigen rente hebt gekozen
                # Eigen rente in % invullen en delen door 100
                return vraag_getal("\nEigen rente per jaar (%): ") / 100
            else:
                print(f"Ongeldige keuze, kies een nummer van 1 tot {eigen_rente}.")
        except ValueError: # Lege invoer of tekst
            print(f"Ongeldige keuze, kies een nummer van 1 tot {eigen_rente}.")

def kies_bank(banken):
    """Gebruiker kan bank kiezen uit genummerd lijstje, geeft de naam terug."""
    namen = list(banken.keys()) # Namen van de banken (de sleutels) worden opgelijst

    while True:
        print("\nKies een bank:")
        for nummer in range(len(namen)): # Loopt door van 0 tot het aantal banken
            naam = namen[nummer] # De naam komt overeen met de juiste index uit de lijst namen
            spaarrente = banken[naam]["spaarrente"] * 100 # Spaarrente in procent dat bij de bank klopt
            leenrente = banken[naam]["leenrente"] * 100 # Leenrente in procent dat bij de bank klopt
            print(f"{nummer + 1}. {naam} (spaarrente {spaarrente:.2f}%, leenrente {leenrente:.2f}%)")

        keuze = input(f"Maak een keuze (1 - {len(namen)}): ").strip()

        try:
            nummer = int(keuze) # Omvormen naar integer (geheel getal)
            if 1 <= nummer <= len(namen): # Als input goed is
                return namen[nummer - 1] # Geeft hij de juiste bank terug (-1 laat index kloppen)
            else:
                print(f"Ongeldige keuze. Kies een nummer van 1 tot {len(namen)}")
        except ValueError: # Lege invoer, tekst, kommagetal of getal buiten interval
            print(f"Ongeldige keuze. Kies een nummer van 1 tot {len(namen)}.")

def vraag_soort():
    """Vraagt welke rente je wil aanpassen."""
    while True:
        print("\nWelke rente wil je aanpassen?")
        print("1. Spaarrente")
        print("2. Leenrente")
        keuze = input("Maak een keuze (1 of 2): ").strip()

        if keuze == "1":
            return "spaarrente"
        elif keuze == "2":
            return "leenrente"
        
        print("Ongeldige keuze. Kies 1 of 2.") # Als het niet 1 en niet 2 is.

# 1. Spaarsimulatie: startbedrag, jaarlijkse storting, aantal jaar --> per jaar kapitaal tonen
def spaarsimulatie(startbedrag, rente, storting, jaren): # Parameters die later worden gevraagd
    # Rente in procent is al gedeeld door 100.

    kapitaal = startbedrag # Kapitaal begint bij startbedrag
    kapitalen = [] # Nu nog lege lijst met al je bedragen

    for jaar in range(1, jaren + 1):
        kapitaal = kapitaal * (1 + rente) + storting # Elk jaar komt storting met rente erbij
        kapitalen.append(kapitaal)

    return kapitalen # Geeft lijstje met al de kapitalen

# 2. Berekenen hoeveel jaar tot doelbedrag
def doelberekening(doel, startbedrag, rente, storting): 
    kapitaal = startbedrag

    if kapitaal >= doel: # Is doel al bereikt aan het begin?
        return 0, kapitaal
    
    for jaar in range(1, 1001): # Maximaal 1000 jaar
        kapitaal = kapitaal * (1 + rente) + storting # Eerst rente, dan storting
        
        if kapitaal >= doel: # Doel!? Dan geven we jaartal met kapitaal
            return jaar, kapitaal

    # Lus is voorbij: Doel wordt na 1000 jaar niet gehaald
    return None, kapitaal # Doel halen gebeurt nooit

# 3. Eindkapitaal per bank met zijn spaarrente, (returnt dictionary met eindkapitaalper bank, en lijst met beste bank(en))
def vergelijk_banken(banken, startbedrag, storting, jaren): # Deze parameters hebben we nodig
    eindkapitalen = {} # Lege dictionary
    hoogste = None 

    for naam in banken:
        # De spaarsimulatie wordt opnieuw gebruikt! Het laatste element is het eindkapitaal.
        kapitalen = spaarsimulatie(startbedrag, banken[naam]["spaarrente"], storting, jaren) # Gebruikt telkens de rente van de bank
        eindkapitalen[naam] = kapitalen[-1] # Index van -1 betekent het laatste getal :) Dat eindkapitaal wordt opgeslagen naast de naam van de juiste bank.

        # Is dit eindkapitaal het eerste bedrag, of is het hoger dan hoogste tot nu toe?
        if hoogste is None or eindkapitalen[naam] > hoogste:
            hoogste = eindkapitalen[naam] # Als dat zo is, wordt dit het hoogste bedrag (dat overeenkomt met naam bank).

    beste_banken = [] # Nu nog lege lijst
    for naam in eindkapitalen: # Voor elke bank
        if eindkapitalen[naam] == hoogste: # Als die bank het hoogste eindkapitaal heeft
            beste_banken.append(naam) # Wordt de naam van deze bank toegevoegd.
 
    return eindkapitalen, beste_banken # Geeft de dictionary en de naam van de beste terug.

# 4. Berekenen lening met vaste maandelijkse afbetaling
def lening(bedrag, jaarrente, maanden): # We moeten eerst nog het aantal maanden weten
    i = jaarrente / 12 # Maandrente
    if i == 0:
        # Delen door 0 gaat niet! Wordt gelijk verdeeld
        afbetaling = bedrag / maanden
    else:
        # a = K * i / (1 - (1 + i)^(-n))
        afbetaling = bedrag * i / (1 - (1 + i) ** (-maanden))
    totaal = afbetaling * maanden # Wat je in totaal moet terugbetalen
    interest = totaal - bedrag # Wat je moet betalen aan interest
    return afbetaling, totaal, interest # Maandeljkse afbetaling, totaal terug te betalen, totale interestkost

# 4.1 Uitbreiding: aflossingstabel
def aflossingstabel(bedrag, jaarrente, maanden, afbetaling):
    """Geeft lijst terug met dictionary per maand: de maand, het rentedeel, het kapitaaldeel en het saldo.
    De jaarrente is gedeeld door 100. De afbetaling komt uit lening()!"""
    i = jaarrente / 12 # maandrente
    saldo = bedrag
    tabel = [] # lege lijst

    for maand in range(1, maanden + 1): # Stopt na de laatste maand. Start bij 1, de + 1 is zodat laatste maand ook meedoet.
        # Rente = berekend op nog openstaande saldo van dat moment.
        rentedeel = saldo * i # Het rentebedrag: het terug te betalen saldo * 0,0x (maandelijkse leenrente i)
        kapitaaldeel = afbetaling - rentedeel # Afbetaling is een vast bedrag, trek hier dus het rentedeel vanaf. Wat overblijft is het bedrag waarmee je je schuld verlaagt.
        saldo -= kapitaaldeel # Voor het volgende saldo, wordt het kapitaaldeel afgetrokken. Dit is het nog openstaande bedrag (excl rente).

        if maand == maanden: # Als we aan de laatste maand zitten, zal er nog een restje overblijven door afrondingen. 
            saldo = 0 # We maken dit 0.

        # Voor elke maand een aparte dictionary, die allemaal in de lijst 'tabel' zitten. [{"m": 1, "r": 30,...}, {"m": 2, "r": 20,...}]
        tabel.append({"maand": maand, "rentedeel": rentedeel, "kapitaaldeel": kapitaaldeel, "saldo": saldo}) # Dictionaryyy
    return tabel # Geeft de lijst met de dictionary's in, terug.

# 5a. Bank toevoegen aan dictionary, geeft dictionary terug. Rentes % zijn gedeeld door 100.
def bank_toevoegen(banken, naam, spaarrente, leenrente):
    banken[naam] = {"spaarrente": spaarrente, "leenrente": leenrente} # Gebruikt parameters die de functie nodig heeft
    return banken

# 5b. Spaarrente of leenrente van een bank aanpassen. Geeft dictionary terug. (Nieuwe rente is gedeeld door 100)
def rente_aanpassen(banken, naam, soort, nieuwe_rente):
    banken[naam][soort] = nieuwe_rente # 'Spaarrente' of 'leenrente' wordt vervangen door de nieuwe rente.
    return banken # Aangepaste dictionary terug

 
# MENU
doorgaan = True
while doorgaan:

    print("\nWat wil je doen?")
    print("1. Spaarsimulatie")
    print("2. Doelberekening")
    print("3. Alle banken vergelijken")
    print("4. Een lening berekenen")
    print("5. Een bank toevoegen of de rente van een bank aanpassen")
    print("6. Stoppen")

    keuze = input("Maak een keuze (1 - 6): ").strip()

    # Op basis van keuze de juiste functie oproepen
    if keuze == "1": 
        startbedrag = vraag_getal("\nStartbedrag (€): ")
        rente = kies_rente(banken, "spaarrente") # Rente is gedeeld door 100
        storting = vraag_getal("\nJaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")

        kapitalen = spaarsimulatie(startbedrag, rente, storting, jaren) # Resultaat in lijst bewaren

        # Tabel tonen :)
        print(f"\nGebruikte spaarrente: {rente * 100:.2f}%") # Procent weergeven --> terug * 100. Afronden op 0,01.
        print(f"\n{'Jaar':<6}{'Kapitaal':>14}") # Nieuwe regel, 6 tekens gereserveerd voor 'Jaar', links uitgelijnd. 14 tekens gereserveerd voor 'Kapitaal', rechts uitgelijnd.
        print("-" * 20) # Lijntje
        for jaar in range(1, jaren + 1):
            print(f"{jaar:<6}{kapitalen[jaar - 1]:>14,.2f}") # - 1 zodat index van kapitalen klopt (kapitalen afgerond op 0,01)

    elif keuze == "2":
        doel = vraag_getal("\nDoelbedrag (€): ")
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = kies_rente(banken, "spaarrente") # Rente is gedeeld door 100
        storting = vraag_getal("\nJaarlijkse storting (€): ")

        #Functie oproepen en beide resultaten (hoelang het duurt, en het kapitaal van dan) bewaren
        jaren, kapitaal = doelberekening(doel, startbedrag, rente, storting)

        # Resultaat laten zien
        print(f"\nGebruikte spaarrente: {rente * 100:.2f}%")
        if jaren is None: # Je geraakt er niet, lus is gestopt na 1000 jaar
            print("\nDit doel haal je nooit.")
        elif jaren == 0:
            print("\nJe hebt je doel al bereikt!")
        else:
            print(f"\nJe doel is behaald na {jaren} jaar. (Jouw kapitaal na {jaren} jaar: € {kapitaal:,.2f})")

    elif keuze == "3":
        # Rente komt uit banken
        startbedrag = vraag_getal("\nStartbedrag (€): ")
        storting = vraag_getal("Jaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")

        eindkapitalen, beste_banken = vergelijk_banken(banken, startbedrag, storting, jaren) # functie gebruikt spaarsimulatie() voor elke bank, met zijn spaarrente

        # Tabel tonen
        print(f"\nVergelijking na {jaren} jaar:")
        print(f"{'Bank':<12}{'Spaarrente':>12}{'Eindkapitaal':>16}") # Enkele aanhalingstekens omdat het al in een f-string staat (kan in principe alijd)
        print("-" * 40) # Lijntje dat overeenkomt met space
        for naam in eindkapitalen: 
            rente = banken[naam]["spaarrente"] * 100 # Om rente weer te geven in % (juiste spaarrente die hoort bij bank)
            print(f"{naam:<12}{rente:>11.2f}%{eindkapitalen[naam]:>16,.2f}") # Rente op 0,01 en eindkapitaal van overeenkomende bank op 0,01. !! de ,.2f betekent duizendtalscheiding

        # Beste bank laten zien
        eindkapitaal = eindkapitalen[beste_banken[0]]
        if len(beste_banken) == 1: # Als er 1 beste bank is
            print(f"\nBeste bank: {beste_banken[0]} (eindkapitaal € {eindkapitaal:,.2f})") # Het eindkapitaal dat hoort bij de beste bank
        else: # Als er meer beste banken zijn
            print(f"\nBeste banken, met hetzelfde eindkapitaal van € {eindkapitaal:,.2f}: ")
            for naam in beste_banken:
                print(f"- {naam}")

    elif keuze == "4":
        bedrag = vraag_getal("\nGeleend bedrag (€): ")
        jaarrente = kies_rente(banken, "leenrente") # De parameters van banken met bijbehorende leenrente worden gebruikt in de functie om deze te tonen.
        jaren = vraag_jaren("\nLooptijd van de lening in jaar: ") # In jaar, zodat de functie vraag_jaren() hergebruikt kan worden.

        maanden = jaren * 12 # Formule die in de functie lening() zit, rekent in maanden

        afbetaling, totaal, interest = lening(bedrag, jaarrente, maanden) # Parameters die net gevraagd zijn in functie duwen

        print(f"\nGebruikte leenrente: {jaarrente * 100:.2f}% per jaar")
        print(f"Looptijd: {maanden} maanden ({jaren} jaar)")
        print(f"De maandelijkse afbetaling:     € {afbetaling:,.2f}")
        print(f"Totaal terug te betalen bedrag: € {totaal:,.2f}")
        print(f"De totale interestkost:         € {interest:,.2f}")

        # AFLOSSINGSTABEL (enkel als gebruiker wil, want lange lening --> veel regels)
        if vraag_ja_nee ("\nWil je de aflossingstabel bekijken? (ja/nee): "): # Is een 'if', dus gebeurt als je True terug hebt gekregen
            tabel = aflossingstabel(bedrag, jaarrente, maanden, afbetaling) # Gebruikt zelfde parameters als net opgevraagd hierboven, afbetaling komt uit de functie lening()

            print(f"\n{'Maand':>6}{'Rentedeel':>14}{'Kapitaaldeel':>16}{'Openstaand saldo':>20}") # Alle kolomkoppen rechts uitgelijnd (^ geeft midden)
            print("-" * 56) # Lijntje :)

            # Elke maand een regel + de totalen worden opgeteld (voor onderaan)
            totaal_rente = 0
            totaal_kapitaal = 0
            for rij in tabel: # Elke rij is 1 maand, met bijbehorende parameters
                totaal_rente += rij["rentedeel"] # Rentedeel van die maand
                totaal_kapitaal += rij["kapitaaldeel"] # Kapitaaldeel van die maand
                print(f"{rij['maand']:>6}{rij['rentedeel']:>14,.2f}"
                      f"{rij['kapitaaldeel']:>16,.2f}{rij['saldo']:>20,.2f}") # Komma voor duizendtallen, op 2 cijfers na komma

            print("-" * 56) # Nog een lijntje
            print(f"{'Totaal':>6}{totaal_rente:>14,.2f}{totaal_kapitaal:>16,.2f}")


    elif keuze == "5":
        print("\n1. Een bank toevoegen") # 2de keuze: toevoegen / aanpassen
        print("2. De rente van een bank aanpassen")
        deelkeuze = input("Maak een keuze (1 of 2): ").strip()
    
        if deelkeuze == "1": # Gegevens bank opvragen
            naam = vraag_banknaam(banken) 
            spaarrente = vraag_getal("Spaarrente per jaar (%): ") / 100
            leenrente = vraag_getal("Leenrente per jaar (%): ") / 100 

            banken = bank_toevoegen(banken, naam, spaarrente, leenrente) # Functie oproepen, in bijgewerkte dictionary bewaren
            print(f"\n{naam} is toegevoegd!")

        elif deelkeuze == "2": # Bank kiezen --> spaarrente of leenrente? --> wat is nieuwe rente?
            naam = kies_bank(banken) # Welke bank?
            soort = vraag_soort() # Spaarrente of leenrente
            oude_rente = banken[naam][soort] * 100 # Haalt de juiste oorspronkelijke rente die bij de bank hoort (voor de print)
            nieuwe_rente = vraag_getal(f"\nNieuwe {soort} per jaar (%): ") / 100

            banken = rente_aanpassen(banken, naam, soort, nieuwe_rente) # In functie steken en bijgewerkte dictionary bijhouden
            print(f"\nDe {soort} van {naam} is aangepast van {oude_rente:.2f}% naar {nieuwe_rente * 100:.2f}%.")
        
        else:
            print("Ongeldige keuze. Kies 1 of 2.")

    elif keuze == "6": # Zodat de doorgaan-vraag niet opnieuw wordt gesteld.
        doorgaan = False
        
    else:
        print("Ongeldige keuze. Kies 1, 2, 3, 4, 5 of 6.")

    if keuze in ["1", "2", "3", "4", "5"]: # Menu komt opieuw na foutmelding ipv doorgaan? ja/nee)
        doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
print("\nTot ziens!")

