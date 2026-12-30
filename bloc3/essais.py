for n in range(1,10):
    print("tour",n)


totale=0
for n in range(1,11):
    totale=totale+n
    print("tour", n, "total", totale)

#si en a suprimer n=n+1 le programme ne s'arrete pas 
n = 1
while n <= 3:
  n=n+1
  print("n à la sortie :", n)

#3 le programme va afficher 1,2,3,5,6,7,
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)


#
while True:
    message=input("message:")
    if message=="stop":
        break
