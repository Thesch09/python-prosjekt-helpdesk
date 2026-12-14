# Theodor Schaathun bruker ikke AI/KI. Professionals have standards /lh
import sys
import os

sys.path.insert(1, r"src/")

#from sak import AapenSak, saker, registrerSak
from cliFunksjoner import lukkProgram
#from lagring import  #lagreSaker

#saker = 
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Hva vil du gjøre?")
    print("1. Registrer en sak")
    print("Skriv X for å avslutte")
    userInput = input().lower().strip()
    if userInput == "x":
        lukkProgram("egg")
        print("Ha det!")
        break