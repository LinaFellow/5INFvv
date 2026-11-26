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

startbedrag = float(input("Startbedrag (€): "))
storting = float(input("Jaarlijkse storting (€): "))
rente = float(input("Rente in %: ")) / 100
jaren = int(input("Aantal jaar: "))

kapitaal = startbedrag

print(f"\n{'Jaar':<6}{'Kapitaal':>12}")
print("-" * 18)

for jaar in range(1, jaren + 1):
    kapitaal = kapitaal * (1 + rente) + storting
    print(f"{jaar:<6}{kapitaal:>12,.2f}")
print(f"Eindkapitaal: {kapitaal:,.2f}")