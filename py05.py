# 24.11.2026 Sille Loo

#Vanusepiiranguga üritus


vanus = int(input("Sisesta vanus: "))
if vanus < 18:
    print("ei")
else:
    print("Sfdssdfsdf")
    
#Matemaatika test (randint)

import random

#a = random.randint(1,10)

#print (a)

#print("--------------")

arv1 = random.randint(1,10)
arv2 = random.randint(1,10)
oige = arv1*arv2
vastus = int(input(f"mis on {arv1} x {arv2}? "))

if vastus == oige :
    print("oige")
else:
    print("vale")