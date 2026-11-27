import sys

sys.path.insert(1, r"src/")

from sak import AapenSak
johnSak = AapenSak("Ny Sak", "Dette er en sak.", "John Sak", [27, 11, 2026], "Lapp")
print(johnSak.tags)
searchQuery = "Saker Sak".split()
for keyword in searchQuery:
    if keyword in johnSak.tags:
        print(johnSak.displayInfo())
        break
    else:
        print("no sak :(")
if searchQuery in johnSak.tags:
    print("SAK")
else:
    print("no sak :(")