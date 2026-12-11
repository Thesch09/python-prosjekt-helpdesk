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
    