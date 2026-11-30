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

# Functie die een bedrag of percentage vraagt en blijft vragen tot het geldig is
def vraag_getal(vraag):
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

def vraag_jaren(vraag): # Vraagt een aantal jaar = geheel getal, min. 1 en blijft vragen tot geldig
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

def kies_rente(banken):
    # Functie die een bank laat kiezen of een eigen rente invullen. 
    # Geeft de spaarrente terug als fractie (0.02 betekent 2%)
    namen = list(banken.keys()) # Zet de sleutelwaarden van de dictionary 'banken' om in een lijst.
    eigen_rente = len(namen) + 1 # Het laatste nummer, om je eigen rente in te voeren, is 1 hoger dan het aantal banken.
    
    while True:
        # Keuzemenu tonen! (eerst banken, dan eigen rente)
        print("\nKies een rente:")
        for nummer in range(len(namen)): # Steeds volgende nummer tot de lengte van 'namen'
            naam = namen[nummer] # De naam van de bank komt overeen met de juiste index in de lijst
            spaarrente = banken[naam]["spaarrente"] * 100 # De juiste spaarrente die overeenkomt met de naam van de bank
            leenrente = banken[naam]["leenrente"] * 100 # De juiste leenrente die overeenkomt met de naam van de bank
            print(f"{nummer + 1}. {naam} (spaarrente {spaarrente:.1f} %, leenrente {leenrente:.1f}%)") # + 1, want index begint anders bij 0. Rente afgerond op 0,1.
        print(f"{eigen_rente}. Eigen rente invullen") # Laatste cijfer

        keuze = input(f"Maak een keuze (1 - {eigen_rente}): ").strip()
        # Proberen of er een nummer is ingevuld
        try:
            nummer = int(keuze) # Omzetten naar geheel getal indien mogelijk
            if 1 <= nummer <= len(namen): # Als input tussen 1 en aantal banken ligt
                # Er is dus een bank gekozen: spaarrente uit dictionary halen
                return banken[namen[nummer - 1]]["spaarrente"] # Pakt de juiste spaarrente van de juiste bank (- 1 zodat index klopt)
            elif nummer == eigen_rente: # Als je voor eigen rente hebt gekozen
                # Eigen rente in % invullen en delen door 100
                return vraag_getal("Eigen rente per jaar (%): ") / 100
        except ValueError: # Lege invoer of tekst
            print(f"Ongeldige keuze, kies een nummer van 1 tot {eigen_rente}.")


def vraag_ja_nee(vraag): # Ja --> True, Nee --> False
    while True:
        antwoord = input(vraag).strip().lower() # Stelt de vraag en slaat antwoord op
        if antwoord == "ja":
            return True
        elif antwoord == "nee":
            return False
        print("Antwoord met ja of nee.") # Bij een ander antwoord



#1. Spaarsimulatie: startbedrag, jaarlijkse storting, aantal jaar --> per jaar kapitaal tonen
def spaarsimulatie(startbedrag, rente, storting, jaren): # Parameters die later worden gevraagd
    # Rente in procent is al gedeeld door 100.

    kapitaal = startbedrag # Kapitaal begint bij startbedrag
    kapitalen = [] # Nu nog lege lijst met al je bedragen

    for jaar in range(1, jaren + 1):
        kapitaal = kapitaal * (1 + rente) + storting # Elk jaar komt storting met rente erbij
        kapitalen.append(kapitaal)

    return kapitalen # Geeft lijstje met al de kapitalen

#2. Berekenen hoeveel jaar tot doelbedrag
def doelberekening(doel, startbedrag, rente, storting): 
    kapitaal = startbedrag

    if kapitaal >= doel: # Is doel al bereikt aan het begin?
        return 0, kapitaal
    
    for jaar in range(1, 1001): # Maximaal 1000 jaar
        kapitaal = kapitaal * (1 + rente) + storting # Eerst rente, dan storting
        
        if kapitaal >= doel: # Doel!? Dan geven we jaartal met kapitaal
            return jaar, kapitaal

    # Lus is voorbij: Doel wordt na 1000 jaar niet gehaald
    return None, kapitaal # Gebeurt nooit

# MENU
doorgaan = True
while doorgaan:

    print("\nWat wil je doen?")
    print("1. Spaarsimulatie")
    print("2. Doelberekening")

    keuze = input("Maak een keuze (1 of 2): ").strip()

    # Op basis van keuze de juiste functie oproepen
    if keuze == "1": 
        startbedrag = vraag_getal("\nStartbedrag (€): ")
        rente = kies_rente(banken) # Rente is gedeeld door 100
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
        rente = kies_rente(banken) # Rente is gedeeld door 100
        storting = vraag_getal("\nJaarlijkse storting (€): ")

        #Functie oproepen en beide resultaten bewaren
        jaren, kapitaal = doelberekening(doel, startbedrag, rente, storting)

        # Resultaat laten zien
        if jaren is None: # Je geraakt er niet, lus is gestopt na 1000 jaar
            print("\nDit doel haal je nooit.")
        elif jaren == 0:
            print("\nJe hebt je doel al bereikt!")
        else:
            print(f"\nJe doel is behaald na {jaren} jaar. (Jouw kapitaal na {jaren} jaar: € {kapitaal:,.2f})")
    else:
        print("Ongeldige keuze. Kies 1 of 2.")

    doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
print("Tot ziens!")

