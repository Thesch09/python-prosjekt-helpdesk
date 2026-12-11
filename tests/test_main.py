import sys
import pytest

sys.path.insert(1, r"src/")

from sak import AapenSak, saker, registrerSak
from cliFunksjoner import overview, confirmInput, wrapText, looksRight
johnSak = AapenSak("Ny Sak", "Dette er en sak.", "John Sak", [27, 11, 2026], "Lapp", 0)
janeSak = AapenSak("En til Sak", "Dette er en til sak.", "Jane Sak", [27, 11, 2026], "Lapp", 5)

print()
print(overview(saker, "yn"))
#registrerSak()

def lagSak(name = str, desc= str, reporter = str, when = list, type = str, priority = int):
    janeSak = AapenSak(name, desc, reporter, when, type, priority)
    return "Lagde ny sak"

@pytest.mark.parametrize("name, desc, reporter, when, type, priority, expect", 
                         [
                            ("Ny Sak", "Dette er en sak.", "Jane Sak", [27, 11, 2026], "Lapp", 0, "Lagde ny sak"),
                            ("En til Sak", "Dette er en til sak.", "Jane Sak", [27, 11, 2026], "Lapp", 5, "Lagde ny sak"),
                            ("Enda en ny Sak", "Dette er enda en sak.", "Jane Sak", [27, 11, 2026], "Lapp", 3, "Lagde ny sak")
                         ])
def test_lagSak(name, desc, reporter, when, type, priority, expect):
    assert lagSak(name, desc, reporter, when, type, priority) == expect

@pytest.mark.parametrize("search, skip, expect",
                         [
                           ("", False, "funket"),
                           ("Saker Sak", False, "search funket"),
                           ("s", True, "search skiptags funket")
                         ])
def test_overview(search, skip, expect):
    assert overview(saker, search, skip) == expect

def test_losSak():
    assert johnSak.losSak() == "Løste saken"

def test_startSak():
    assert janeSak.startSak() == "Denne saken er nå under arbeid"

# Den neste testen eksisterer kun på grunn av at skuddår eksisterer
def delPaa4(num):
    if num % 4 == 0:
        return "ja"
    return "nei"

@pytest.mark.parametrize("num, expect",
                         [
                           (4, "ja"),
                           (2028, "ja"),
                           (3, "nei"),
                           (2026, "nei")
                         ])
def test_kanDetDelesMed4(num, expect): # The award loosing spinoff to Is it Cake?
    assert delPaa4(num) == expect

@pytest.mark.parametrize("userInput, expect",
                         [
                             ("E", "No problem here"),
                             ("", "FK"),
                             ("1234567890", "No problem here"),
                             ("elvelvelvel", "FL")
                         ])
def test_confirmInput(userInput, expect):
    assert confirmInput(1, 10, "FK", "FL", userInput) == expect

@pytest.mark.parametrize("text, wraplimit, expect",
                         [
                             ("Johnathan Text", 10, "YOUR        LONG"),
                             ("YOUR        LONG", 40, ":) tootoo")
                         ])
def test_textWrap(text, wraplimit, expect):
    assert wrapText(text, wraplimit, True) == expect

@pytest.mark.parametrize("userInput, testInput, expect",
                         [
                             ("The Bee Movie", "ja", "cont"),
                             ("Lorem Ipsum", "yes", "cont"),
                             ("Loss", "y", "cont"),
                             ("John Correct", "", "cont"),
                             ("Balthazar Incorrect", "nada", "resetaroony")
                         ])
def test_ifItLooksRight(userInput, testInput, expect):
    assert looksRight(userInput, True, testInput) == expect