from cliFunksjoner import confirmInput, wrapText, looksRight
from lagring import sjekkFil
import json

saker = []

class SakLager:
    def __init__(self, name = str, desc= str, reporter = str, when = list, type = str, priority = int):
        saker.append(self)
        self.name = name
        self.desc = desc
        self.reporter = reporter
        self.when = when
        self.type = type # email | snakk | lapp
        self.priority = priority

        self.status = ""
        self.tags = reporter.split() + name.split()

    def displayInfo(self):
        return "Dette er saklager, du har brukt feil konstruktur i koden"

    def displayDetailedInfo(self):
        return "Dette er saklager, du har brukt feil konstruktur i koden"

class AapenSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = list, type = str, priority = int):
        super().__init__(name, desc, reporter, when, type, priority)
        self.status = "åpen"

    def displayInfo(self):
        return "Dette er en åpen sak"

    def losSak(self):
        while True: # Lag løst dato
            lostList = [input("Når ble saken løst? (dag, nummer)\n"), input("Når ble saken løst? (måned, nummer)\n"), input("Når ble saken løst? (år, nummer)\n")]
            # Sjekk at det er heltall
            notWhole = False
            for i, datePart in enumerate(lostList):
                try:
                    lostList[i] = int(datePart)
                except:
                    print(f"'{datePart}' er ikke et heltall")
                    notWhole = True
                    break
            if notWhole:
                continue

            # Sjekk om dag/måned er større/mindre enn de kan være
            dateChecked = sjekkDato(lostList)
            if dateChecked in ["Måneden er for lav", "Dagen er for lav", "Dagen er for høy i forhold til måneden"]:
                print(dateChecked)
                continue

            if looksRight(f"{lostList[0]}.{lostList[1]}.{lostList[2]}") == "cont":
                break

        while True: # Hva var løsningen?
            losning = input("Hvordan ble det løst?\n").strip()
            testetInput = confirmInput(25, 4000, "Løsningen er for kort", "Løsningen er for langt", losning)
            if testetInput == "No problem here": # This is an EarthBound reference
                if looksRight(losning) == "cont":
                    break
            else:
                print(testetInput)

        nySak = LostSak(self.name, self.desc, self.reporter, self.when, self.type, self.priority, lostList, losning)
        saker.remove(self)
        return "Løste saken"

    def startSak(self):
        self.status = "under arbeid"
        return "Denne saken er nå under arbeid"

    def displayDetailedInfo(self):
        print(f"{self.name} --- {self.reporter} --- {self.status}")
        print(f"{self.when[0]}.{self.when[1]}.{self.when[2]} --- [{self.priority}] {self.type}")
        print(wrapText(self.desc, 40))

        while True:
            print("Hva vil du gjøre?")
            print("1. Løs sak")
            if self.status != "under arbeid":
                print("2. Start sak")
            print("Skriv X for å gå tilbake")
            userInput = input().strip().lower()
            if userInput == "x":
                break
            elif userInput == "1":
                self.losSak()
                break
            elif userInput == "2":
                self.startSak()
                break

class LostSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = list, type = str, priority = int, lostTid = list, losning = str):
        super().__init__(name, desc, reporter, when, type, priority)
        self.status = "løst"
        self.lostTid = lostTid
        self.losning = losning

    def displayInfo(self):
        return "Denne saken er løst"

    def displayDetailedInfo(self):
        print(f"{self.name} --- {self.reporter} --- {self.status}")
        print(f"{self.when[0]}.{self.when[1]}.{self.when[2]} --- [{self.priority}] {self.type}")
        print(wrapText(self.desc, 40))
        print(wrapText(self.losning, 40))
        print(f"{self.lostTid[0]}.{self.lostTid[1]}.{self.lostTid[2]}")

def sjekkDato(liste):
    # Måneden sjekkes først fordi 1) det er enklere å finne ut, 2) måneden er nødvendig for dagen
    # År trengs ikke å sjekkes
    if liste[1] > 12:
        return "Måneden er for høy"
    if liste[1] < 1:
        return "Måneden er for lav"

    # Dag < 1 først fordi ingen måneder har mindre enn 1 dag
    if liste[0] < 1:
        return "Dagen er for lav"
    if liste[1] in [1,3,5,7,8,10,12]:
        if liste[0] > 31:
            return "Dagen er for høy i forhold til måneden"
    elif liste[1] != 2:
        if liste[0] > 30:
            return "Dagen er for høy i forhold til måneden"
    elif liste[2] % 4 == 0:
        if liste[0] > 29:
            return "Dagen er for høy i forhold til måneden"
    else:
        if liste[0] > 28:
            return "Dagen er for høy i forhold til måneden"

def registrerSak():

    while True:
        while True: # Navn på saken
            name = input("Hva er problemet?\n").strip()
            testetInput = confirmInput(1, 25, "Navnet er for kort", "Navnet er for langt", name)
            if testetInput == "No problem here": # This is an EarthBound reference
                if looksRight(name) == "cont":
                    break
            else:
                print(testetInput)

        while True: # Beskrivelse av saken
            desc = input("Forklar hva problemet er og hvordan det skjedde.\n").strip()
            testetInput = confirmInput(25, 4000, "Beskrivelsen er for kort", "Beskrivelsen er for langt", desc)
            if testetInput == "No problem here": # This is an EarthBound reference
                if looksRight(desc) == "cont":
                    break
            else:
                print(testetInput)

        while True: # Navn på den som raporterte problemet
            reporter = input("Hvem raporterte problemet?\n").strip()
            testetInput = confirmInput(1, 100, "Navnet er for kort", "Navnet er for langt", reporter)
            if testetInput == "No problem here": # This is an EarthBound reference
                if looksRight(reporter) == "cont":
                    break
            else:
                print(testetInput)

        while True: # Få raporteringstiden fra bruker. Nesten 1:1 kopi av den i losSak i AapenSak
            when = [input("Når ble saken raportert? (dag, nummer)\n").strip(), input("Når ble saken raportert? (måned, nummer)\n").strip(), input("Når ble saken raportert? (år, nummer)\n").strip()]
            # Sjekk at det er heltall
            notWhole = False
            for i, datePart in enumerate(when):
                try:
                    when[i] = int(datePart)
                except:
                    print(f"'{datePart}' er ikke et heltall")
                    notWhole = True
                    break
            if notWhole:
                continue

            # Sjekk om dag/måned er større/mindre enn de kan være
            dateChecked = sjekkDato(when)
            if dateChecked in ["Måneden er for lav", "Dagen er for lav", "Dagen er for høy i forhold til måneden"]:
                print(dateChecked)
                continue

            if looksRight(f"{when[0]}.{when[1]}.{when[2]}") == "cont":
                    break

        while True: # Typen på saken
            typesak = input("Hva slags type sak er det?\n(typene er: annet, internett, strøm og skjerm)\n").strip()
            testetInput = confirmInput(1, 50, "Svaret er for kort", "Svaret er for langt", typesak)
            if testetInput == "No problem here": # This is an EarthBound reference
                if typesak.lower() in ["annet", "internett", "strøm", "skjerm"]:
                    if looksRight(typesak) == "cont":
                        break
                else:
                    print("Ukjent type")
            else:
                print(testetInput)

        while True: # Navn på den som raporterte problemet
            priority = input("Hvor viktig er det at dette blir fikset? 0 (ikke viktig i det hele tatt) til 5 (VELDIG viktig)\n").strip()
            testetInput = confirmInput(1, 1, "Tallet er for kort", "Tallet er for langt", priority)
            if testetInput == "No problem here": # This is an EarthBound reference
                try:
                    priority = int(priority)
                except ValueError:
                    print(f"'{priority}' er ikke et helt tall")
                    continue
                if priority < 0:
                    print(f"'{priority}' er mindre enn null")
                    continue
                elif priority > 5:
                    print(f"'{priority}' er mer enn fem")
                    continue
                if looksRight(priority) == "cont":
                    break
            else:
                print(testetInput)


        print(f"Ser dette riktig ut?")
        print(f"Problem: {name}")
        print(f"Innmelder: {reporter}")
        print(f"Prioritet: {priority}")
        print(wrapText(desc, 40))
        print(f"{when[0]}.{when[1]}.{when[2]}")
        print(f"Type: {typesak}")
        if input("Ja/Nei\n").lower() in ["ja", "yes", "y", ""]:
            nySak = AapenSak(name, desc, reporter, when, typesak, priority)
            break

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