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
            
            print(f"Ser dette riktig ut? '{lostList[0]}.{lostList[1]}.{lostList[2]}'")
            if input("Ja/Nei\n").lower() in ["ja", "yes", "y", ""]:
                break

        while True: # Hva var løsningen?
            losning = input("Hvordan ble det løst?\n")
            print(f"Ser dette riktig ut? '{losning}'")
            if input("Ja/Nei\n").lower() in ["ja", "yes", "y", ""]:
                break

        nySak = LostSak(self.name, self.desc, self.reporter, self.when, self.type, self.priority, lostList, losning)
        saker.remove(self)
        return "Løste saken"

class LostSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = list, type = str, priority = int, lostTid = list, losning = str):
        super().__init__(name, desc, reporter, when, type, priority)
        self.status = "løst"
        self.lostTid = lostTid
        self.losning = losning

    def displayInfo(self):
        return "Denne saken er løst"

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
        name = input("Hva er problemet?\n")
        if len(name) < 1:
            print("Navnet er for kort")
        elif len(name) > 26:
            print("Navnet er for langt")
        else:
            break
    while True:
        desc = input("Forklar hva problemet er og hvordan det skjedde.\n")
        if len(desc) < 26:
            print("Beskrivelsen er for kort")
        elif len(desc) > 4000:
            print("Beskrivelsen er for lang")
        else:
            break
    reporter = input("Hvem raporterte problemet?\n")
    when = input("Når ble problemet raportert?\n")
    typesak = input("Hvem raporterte problemet?\n")
    priority = input("Hvor viktig er det at dette blir fikset?\n")