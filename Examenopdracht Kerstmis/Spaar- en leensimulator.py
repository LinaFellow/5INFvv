# Opdracht: 
# Programma dat spaarrekeningen en leningen van verschillende banken vergelijkt. 
# De rente is samengesteld: elk jaar krijg je ook rente op de rente.

# Startgegevens:
banken = {
    "Bank Noord": {"spaarrente": 0.020, "leenrente": 0.055},
    "Bank Zuid":  {"spaarrente": 0.025, "leenrente": 0.060},
    "Bank Oost":  {"spaarrente": 0.015, "leenrente": 0.045},
}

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
                print("Het getal mag niet negatief zijn.")
        except ValueError:
            print("Geef een geldig aantal jaar in! (Bv. 5)")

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
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = vraag_getal("Rente per jaar (%): ") / 100
        storting = vraag_getal("Jaarlijkse storting (€): ")
        jaren = vraag_jaren("Aantal jaar: ")

        kapitalen = spaarsimulatie(startbedrag, rente, storting, jaren) # Resultaat in lijst bewaren

        print(f"\n{'Jaar':<6}{'Kapitaal':>14}")
        print("-" * 20)
        for jaar in range(1, jaren + 1):
            print(f"{jaar:<6}{kapitalen[jaar - 1]:>14,.2f}")

    elif keuze == "2":
        doel = vraag_getal("Doelbedrag (€): ")
        startbedrag = vraag_getal("Startbedrag (€): ")
        rente = vraag_getal("Rente per jaar (%): ") / 100
        storting = vraag_getal("Jaarlijkse storting (€): ")
        #Functie oproepen en beide resultaten bewaren
        jaren, kapitaal = doelberekening(doel, startbedrag, rente, storting)

        if jaren is None: # Je geraakt er niet, lus is gestopt na 1000 jaar
            print("Dit doel haal je nooit.")
        elif jaren == 0:
            print("Je hebt je doel al bereikt!")
        else:
            print(f"Je doel is behaald na {jaren} jaar. (Jouw kapitaal na {jaren} jaar: € {kapitaal:,.2f})")
    else:
        print("Ongeldige keuze. Kies 1 of 2.")

    doorgaan = vraag_ja_nee("\nWil je nog iets uitvoeren? (ja/nee): ")
print("Tot ziens!")

