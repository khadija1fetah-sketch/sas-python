prix=float(input("entrer un prix:"))
heure=int(input("heure(0-23):"))
if heure<0 or heure>23:
    print("l'heure n'exicte pas")
if prix<0:
    print("le prix ne peut pas etre négatif")
if heure>=20:
    print(f"prix a payer:{prix*1.5:.2f}DH")
elif heure<6:
    print(f"prix a payer:{prix*1.5:.2f}DH")
else:
    print(f"prix a payer:{prix:.2f}DH")

