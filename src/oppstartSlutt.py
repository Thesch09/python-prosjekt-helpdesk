from lagring import lagreSaker, sjekkFil
from sak import lastInn

def lukkProgram(liste):
    if input("Vil du lagre?").lower().strip() not in ["ja", "yes", "y", ""]:
        if input("Er du sikker?").lower().strip() not in ["ja", "yes", "y", ""]:
            return "ikke lagret"

    userInput = input("Hvor skal det lagres?\nSkriv ingenting for default (saker)\n").lower().strip()
    if userInput == "":
        userInput = "saker"
    lagreSaker(liste, f"data/{userInput}.json")
    return "lagret"

def oppstart():
    while True:
        userInput = input("Hvilken fil vil du åpne?").strip()
        if sjekkFil(userInput) == "fant ikke filen":
            print("Kan ikke finne den filen...")
            continue
        break
    lastInn()