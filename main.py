# Theodor Schaathun bruker ikke AI/KI. Professionals have standards /lh
import sys
import os

sys.path.insert(1, r"src/")

from sak import registrerSak
from oppstartSlutt import oppstart, lukkProgram, hvaKanMan

saker = oppstart() 
input()
while True:
    userInput = hvaKanMan()
    if userInput == "x":
        lukkProgram(saker)
        break
    elif userInput == "1":
        registrerSak()