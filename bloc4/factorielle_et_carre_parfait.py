def factorielle(n):
    resultat = 1
    for i in range(1,n+1 ):
        resultat = resultat * i
    return resultat


def est_carre_parfait(nombre):
    i = 0

    while i * i <= nombre:
        if i * i == nombre:
            return True

        i = i + 1

    return False


print(factorielle(5))
print(factorielle(0))

print(est_carre_parfait(36))
print(est_carre_parfait(37))
print(est_carre_parfait(0))