import sys
import pytest

sys.path.insert(1, r"src/")

from lagring import sjekkFil, lagre

print(sjekkFil(r"data/saker.json"))

@pytest.mark.parametrize("fil, expect",
                         [
                             (r"data/saker.json", "Ingen problemer med henting av fil"),
                             (r"src/lagring.py", "Ingen problemer med henting av fil"),
                             ("John Nonexistantfile", "fant ikke filen")
                         ])
def test_sjekkFil(fil, expect):
    assert sjekkFil(fil) == expect

@pytest.mark.parametrize("liste, hvor, testExtra, expect",
                         [
                             ([1,2,3,4,5,6,7,8,9,10], r"data/saker.json", None, "lagret"),
                             ([1,2,3,4,5,6,7,8,9,10], r"data/sake.json", "ja", "lagret"),
                             ([1,2,3,4,5,6,7,8,9,10], r"data/sker.json", "nope", "ville ikke lagre")
                         ])
def test_lagreTilFil(liste, hvor, testExtra, expect):
    assert lagre(liste, hvor, True, testExtra) == expect