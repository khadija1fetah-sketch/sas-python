note=float(input("note sur 20:"))
if note>=10 and note<12:
    print("passable")
elif note>=12 and note<14:
    print("assez bien")
elif note>=14 and note<16:
    print("bien")
elif note>=16 and note<=20:
    print("très bien")
elif note<0 or note>20:
    print("invalide")
elif note<10:
    print("non admis")