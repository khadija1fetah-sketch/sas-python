# parceque en a utiliser print il faut utiliser return pour renvoyer la valeur de la fonction

def double(x):
    return x * 2

assert double(0) == 0    # le programme va annoncer assertionError parceque une assertion est fausse
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")


#
"""note=float(input("note sur 20: "))
def mention(note):
    if note>=10 and note<12:
        return "passable"
    elif note>=12 and note<14:
        return "assez bien"
    elif note>=14 and note<16:
        return "bien"
    elif note>=16 and note<=20:
        return "très bien"
    elif note<0 or note>20:
        return "invalide"
    elif note<10:
        return "non admis"
print(mention(note))"""


#
while True:
    note = float(input("note sur 20: "))

    def mention(note):
        if note >= 10 and note < 12:
            return "passable"
        elif note >= 12 and note < 14:
            return "assez bien"
        elif note >= 14 and note < 16:
            return "bien"
        elif note >= 16 and note <= 20:
            return "très bien"
        elif note < 0 or note > 20:
            return "invalide"
        elif note < 10:
            return "non admis"

    print(mention(note))

    if note >= 0 and note <= 20:
        break