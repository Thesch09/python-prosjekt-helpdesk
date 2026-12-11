import os
import json

def sjekkFil(fil):
    if os.path.exists(fil):
        return "Ingen problemer med henting av fil"
    return "fant ikke filen"

def lagre(liste, hvor, testMode = False, testExtra = None):
    if sjekkFil(hvor) == "fant ikke filen":
        if testMode:
            if testExtra not in ["ja", "yes", "y", ""]:
                return "ville ikke lagre"
        elif input("Fant ikke den filen, vil du lage den?\n").strip().lower() not in ["ja", "yes", "y", ""]:
            return "ville ikke lagre"
            print("yes")
    with open(hvor, "w") as filip:
        filip.write(json.dumps(liste))
    return "lagret"
#lagre([1], "a")