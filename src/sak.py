class SakLager:
    def __init__(self, name = str, desc= str, reporter = str, when = str, type = str):
        self.name = name
        self.desc = desc
        self.reporter = reporter
        self.when = when
        self.type = type # email | snakk | lapp
        self.status = ""
        self.tags = reporter.split() + name.split()

class AapenSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = str, type = str):
        super().__init__(name, desc, reporter, when, type)
        self.status = "ny"

class LostSak(SakLager):
    def __init__(self, name = str, desc = str, reporter = str, when = str, type = str, lostTid = str, losning = str):
        super().__init__(name, desc, reporter, when, type)
        self.status = "løst"
        self.lostTid = lostTid
        self.losning = losning