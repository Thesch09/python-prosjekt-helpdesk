def overview(liste, search = ""):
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
    for case in liste:
        for keyword in split:
            if keyword in case.tags:
                print(f"{case.name}: Funnet med tags")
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
                if letter in nameLetters:
                    print(f"{case.name}: Funnet med bokstaver")
                    break

    return "search funket"