import sys
import pytest

sys.path.insert(1, r"src/")

from sak import AapenSak, saker
from cliFunksjoner import overview
johnSak = AapenSak("Ny Sak", "Dette er en sak.", "John Sak", [27, 11, 2026], "Lapp")
janeSak = AapenSak("En til Sak", "Dette er en til sak.", "Jane Sak", [27, 11, 2026], "Lapp")

print()
print(overview(saker, "Ny"))

def lagSak(name = str, desc= str, reporter = str, when = list, type = str):
    janeSak = AapenSak(name, desc, reporter, when, type)
    return "Lagde ny sak"

@pytest.mark.parametrize("name, desc, reporter, when, type, expect", 
                         [
                            ("Ny Sak", "Dette er en sak.", "Jane Sak", [27, 11, 2026], "Lapp", "Lagde ny sak"),
                            ("En til Sak", "Dette er en til sak.", "Jane Sak", [27, 11, 2026], "Lapp", "Lagde ny sak"),
                            ("Enda en ny Sak", "Dette er enda en sak.", "Jane Sak", [27, 11, 2026], "Lapp", "Lagde ny sak")
                         ])
def test_lagSak(name, desc, reporter, when, type, expect):
    assert lagSak(name, desc, reporter, when, type) == expect, "Feil i calcDist. Kanskje speed ikke blir ganget med hours"

@pytest.mark.parametrize("search, skip, expect",
                         [
                           ("", False, "funket"),
                           ("Saker Sak", False, "search funket"),
                           ("s", True, "search skiptags funket")
                         ])
def test_overview(search, skip, expect):
    assert overview(saker, search, skip) == expect