'''
Gissa_Talet.PY: Ett spel där spelaren ska gissa ett slumpmässigt tal

__author__  = "Casper Oldsberg"
__version__ = "1.0.0"
__email__   = "casper.oldsberg@elev.ga.dbgy.se"
'''

from random import randint

print("välkommen till gissa talet!")
print("gissa ett tal mellan ett och hundra.")
print("du har 7 försök, skriv q för att avsluta")

while True:
    tal = randint(1, 100)
    forsok = 7
    ratt = False

    while forsok > 0:
        print("\nFörsök kvar:", forsok)
        gissning = input("Din gissning: ")

        if gissning.upper() == "Q":
            print("Spelet avslutas.")
            quit()

        if not gissning:
            print("Du måste skriva något!")
            continue

        try:
            gissning = int(gissning)
        except ValueError:
            print("Du måste skriva en siffra!")
            continue

        if gissning < 1 or gissning > 100:
            print("Skriv ett tal mellan 1 och 100!")
            continue

        forsok = forsok - 1

        if gissning == tal:
            print("Rätt! Du vann!")
            ratt = True
            break

        elif gissning > tal:
            print("För högt!")

        else:
            print("För lågt!")

    if ratt == False:
        print("Du förlorade! Talet var", tal)

    igen = input("Vill du spela igen? (ja/nej): ")

    if igen.lower() == "ja":
        print("Då kör vi igen!")

    else:
        print("Tack för att du spelade!")
        break