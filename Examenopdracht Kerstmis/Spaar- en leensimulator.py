# Opdracht: 
# Programma dat spaarrekeningen en leningen van verschillende banken vergelijkt. 
# De rente is samengesteld: elk jaar krijg je ook rente op de rente.

# Startgegevens:
banken = {
    "Bank Noord": {"spaarrente": 0.020, "leenrente": 0.055},
    "Bank Zuid":  {"spaarrente": 0.025, "leenrente": 0.060},
    "Bank Oost":  {"spaarrente": 0.015, "leenrente": 0.045},
}

#1. Spaarsimulatie: startbedrag, jaarlijkse storting, aantal jaar --> per jaar kapitaal tonen
def spaarsimulatie():
    startbedrag = float(input("Startbedrag (€): "))
    storting = float(input("Jaarlijkse storting (€): "))
    rente = float(input("Rente in %: ")) / 100
    jaren = int(input("Aantal jaar: "))

    kapitaal = startbedrag # Kapitaal begint bij startbedrag

    print(f"\n{'Jaar':<6}{'Kapitaal':>12}") # titels van de tabel
    print("-" * 18) # Lijntje van de tabel

    for jaar in range(1, jaren + 1):
        kapitaal = kapitaal * (1 + rente) + storting # Elk jaar komt storting met rente erbij
        print(f"{jaar:<6}{kapitaal:>12,.2f}") # Tabelregel getoond
    print(f"Eindkapitaal: {kapitaal:,.2f}")

#2. Berekenen hoeveel jaar tot doelbedrag
def doelberekening():
    doel = float(input("Doelbedrag (€): "))
    startbedrag = float(input("Startbedrag (€): "))
    rente = float(input("Rente per jaar (%): ")) / 100
    storting = float(input("Jaarlijkse storting (€): "))

    kapitaal = startbedrag

    if kapitaal >= doel: # Is doel al bereikt aan het begin?
        print("Je doel is al bereikt!")
    else:
        for jaar in range(1, 1001): # Maximaal 1000 jaar
            kapitaal = kapitaal * (1 + rente) + storting # Eerst rente, dan storting
            if kapitaal >= doel:
                print(f"Je doel is behaald na {jaar} jaar. (Jouw kapitaal na {jaar} jaar: € {kapitaal:.2f})")
                break
        else: # Enkel als lus niet met break is gestopt
            print("Dit doel haal je nooit.")

# MENU
print("Welkom! Wat zou je graag willen doen?")
print("1. Spaarsimulatie")
print("2. Doelberekening")

keuze = input("Maak een keuze (1 of 2): ").strip()
# Op basis van keuze de juiste funcite oproepen
if keuze == "1": 
    spaarsimulatie() 
elif keuze == "2":
    doelberekening()
else:
    print("Ongeldige keuze, kies 1 of 2.")

