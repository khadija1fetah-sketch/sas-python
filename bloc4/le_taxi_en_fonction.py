
def prix_course (compteur,heure):
    if heure<0 or heure>23:
        return "l'heure n'exicte pas"
    if compteur<0:
        return "le prix ne peut pas etre négatif"
    if heure>=20:
        return compteur*1.5
    elif heure<6:
        return compteur*1.5
    else:
         return compteur
print(prix_course(10, 7))
assert prix_course(10,19)==10
assert prix_course(10,20)==15.0
assert prix_course(10,5)==15.0
print( "tous bien")

