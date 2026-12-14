import os
import json
from sak import AapenSak, LostSak, saker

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
        filip.write(json.dumps(liste, indent = 4))
    return "lagret"

def convertToList(listo, testMode = False):
    newList = []
    for item in listo:
        if item.status == "":
            continue
        else:
            newList.append({"status":item.status, "name":item.name, "desc":item.desc, "reporter":item.reporter, "when":item.when, "type":item.type,"priority":item.priority})
            if item.status == "løst":
                newList[-1].update({"løst tid":item.lostTid, "løsning":item.losning})

    if testMode:
        return "konverterte til liste"
    return newList

def lastInn(fil):
    global saker
    if sjekkFil(fil) == "fant ikke filen":
        print("Den filen finnes ikke og kan derfor ikke bli lastet inn")
        return "inaccessible file"
    with open(fil, "r") as jason:
        listo = json.loads(jason.read())

    for item in listo:
        if item["status"] == "løst":
            nySak = LostSak(item["name"], item["desc"], item["reporter"], item["when"], item["type"], item["priority"], item["løst tid"], item["løsning"])
            continue
        nySak = AapenSak(item["name"], item["desc"], item["reporter"], item["when"], item["type"], item["priority"])

    return "lastet inn"

#lagre([1], "a")