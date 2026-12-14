from lagring import lagreSaker, sjekkFil
from sak import lastInn, saker
import os

def lukkProgram(liste):
    if input("Vil du lagre?\n").lower().strip() not in ["ja", "yes", "y", ""]:
        if input("Er du sikker?\n").lower().strip() not in ["ja", "yes", "y", ""]:
            return "ikke lagret"

    userInput = input("Hvor skal det lagres?\nSkriv ingenting for default (saker)\n").lower().strip()
    if userInput == "":
        userInput = "saker"
    lagreSaker(liste, f"data/{userInput}.json")
    print("Ha det!")
    return "lagret"

def oppstart():
    while True:
        userInput = input("Hvilken fil vil du åpne?\nSkriv ingenting for default (saker)\n").strip()
        if userInput == "":
            userInput = "saker"
        userInput = f"data/{userInput}.json"
        if sjekkFil(userInput) == "fant ikke filen":
            print("Kan ikke finne den filen...")
            continue
        break
    print(lastInn(userInput))
    return saker

def hvaKanMan():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Hva vil du gjøre?")
    print("1. Registrer en sak")
    print("2. Vis saker")
    print("Skriv X for å avslutte")
    return input().lower().strip()