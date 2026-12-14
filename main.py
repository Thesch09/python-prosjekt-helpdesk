# Theodor Schaathun bruker ikke AI/KI. Professionals have standards /lh
import sys
import os

sys.path.insert(1, r"src/")

from sak import registrerSak, saker
from oppstartSlutt import oppstart, lukkProgram, hvaKanMan
from cliFunksjoner import sortedSearch

oppstart() 
input()
while True:
    userInput = hvaKanMan()
    if userInput == "x":
        lukkProgram(saker)
        break
    elif userInput == "1":
        registrerSak()
    elif userInput == "2":
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Hvordan vil du ha det sortert?")
            print("1. Etter prioritet")
            #print("2. Etter innmelder")
            print("Skriv X for å gå tilbake")
            userInput = input().strip().lower()
            print()
            if userInput == "x":
                break
            elif userInput == "1":
                while True:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    sortedList = sortedSearch(saker)
                    print("<- -  -  - ->")
                    print("Hva vil du gjøre?")
                    print("Skriv X for å gå tilbake")
                    print("Skriv et tall for å se på den saken")
                    userInput = input().strip().lower()
                    if userInput == "x":
                        break
                    try:
                        userInput = int(userInput)
                    except ValueError:
                        print(f"'{userInput}' er ikke et heltall")
                        input()
                        continue
                    if userInput < 1:
                        print(f"'{userInput}' er mindre enn 1")
                        input()
                        continue
                    if userInput > len(sortedList):
                        print(f"'{userInput}' er høyere enn {len(sortedList)}")
                        input()
                        continue
                    print(sortedList[userInput-1].displayDetailedInfo())
                    input()
