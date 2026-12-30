essaie = 0

while True:
    nombre = int(input("Donner un nombre : "))
    essaie = essaie + 1

    if nombre < 37:
        print("Trop petit")

    elif nombre > 37:
        print("Trop grand")

    else:
        print(f"Trouvé en {essaie} essais !")
        break