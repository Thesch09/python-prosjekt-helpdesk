saker = []

class SakLager:
    def __init__(self, name = str, desc= str, reporter = str, when = list, type = str):
        saker.append(self)
        self.name = name
        self.desc = desc
        self.reporter = reporter
        self.when = when
        self.type = type # email | snakk | lapp
        self.status = ""
        self.tags = reporter.split() + name.split()

    def displayInfo(self):
        return "Dette er saklager, du har brukt feil konstruktur i koden"

class AapenSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = list, type = str):
        super().__init__(name, desc, reporter, when, type)
        self.status = "åpen"

    def displayInfo(self):
        return "Dette er en åpen sak"

class LostSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = list, type = str, lostTid = list, losning = str):
        super().__init__(name, desc, reporter, when, type)
        self.status = "løst"
        self.lostTid = lostTid
        self.losning = losning

    def displayInfo(self):
        return "Denne saken er løst"