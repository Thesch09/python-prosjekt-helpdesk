import textwrap

def wrapText(text, wraplimit, testMode = False):
    if testMode:
        print(textwrap.fill(text, wraplimit))
        if len(text) > wraplimit:
            return "YOUR        LONG"
        return ":) tootoo"
    return textwrap.fill(text, wraplimit)

def overview(liste, search = "", skipTags = False):
    # Del searchet i biter
    if search != "":
        split = search.split(" ")
        print(search[0:])
        searchLetters = []
        for letter in search:
            searchLetters.append(letter.lower())
            print(searchLetters)

    # Hvis search er tom så bare print de ut
    if search == "":
        for case in liste:
            print(case)
        return "funket"

    # Sjekk for tags
    tagsNotFound = True
    if not skipTags:
        for case in liste:
            for keyword in split:
                if keyword in case.tags:
                    print(f"{case.name}: {case.displayInfo()}")
                    tagsNotFound = False
                    break

    # Hvis ingen tags ble funnet, sjekk bokstaver
    if tagsNotFound:
        for case in liste:
            nameLetters = []
            for letter in case.name:
                if letter != " ":
                    nameLetters.append(letter.lower())
            for letter in searchLetters:
                if letter not in nameLetters:
                    break
            else:
                print(f"{case.name}: {case.displayInfo()}")
                    

    if skipTags:
        return "search skiptags funket"
    return "search funket"

def confirmInput(minLetters, maxLetters, minText, maxText, userInput):
    if len(userInput) < minLetters:
        return minText
    if len(userInput) > maxLetters:
        return maxText
    return "No problem here" # This is an EarthBound reference

def looksRight(userInput, testMode = False, testInput = None):
    if testMode:
        if testInput in ["ja", "yes", "y", ""]:
            return "cont"
        return "resetaroony"  
    
    print(f"Ser dette riktig ut? '{userInput}'")
    if input("Ja/Nei\n").lower() in ["ja", "yes", "y", ""]:
        return "cont"
    return "resetaroony"

def sortedSearch(listo):
    newList = []
    doneList = []
    for sak in listo:
        if sak.status == "løst":
            if len(doneList) == 0:
                doneList.append(sak)
            else:
                for i, item in enumerate(doneList):
                    if item.priority <= sak.priority:
                        doneList.insert(i, sak)
                        break
                else:
                    doneList.append(sak)
            continue

        if len(newList) == 0:
            newList.append(sak)
        else:
            for i, item in enumerate(newList):
                if item.priority <= sak.priority:
                    newList.insert(i, sak)
                    break
            else:
                newList.append(sak)

    newList.extend(doneList)

    for i, sak in enumerate(newList):
        print(f"{i+1}. [{sak.priority}]{sak.name}: {sak.displayInfo()}")

    return newList