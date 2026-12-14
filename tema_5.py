#import minu_oma_module
from Minu_Oma_module import *


#tervita() funktsiooni kasutamine
tervita("Kasutaja")
nimi1=input("Sisesta oma nimi: ")
tervita(nimi)


#summa() funktsiooni kasutamine
a = int(input("Sisesta esimene arv:" ))
b = int(input("Sisesta teine arv: "))
tulemus = summa(a, b)
print(f"Kahe arvu summa on: {tulemus}")

tulemus=summa(5, 10)
print(f"Kahe arvu summa on: {tulemus}")

#summa_ja_korrutis() funktsioon kasutamine
a= float(input("Sisesta esimene arv: "))
b = float(input("Sisesta teine arv: "))
tulemus_s, tulemus_k = summa_ja_korrutis(a, b)
print(f"Kahe arvu summa on: {tulemus_s}")
print(f"Kahe arvu korrutis on: {tulemus_k}")

#arvuta_käibemaks() funktsiooni kasutamine
hind_kaibemaksuga=arvuta_käibemaks()
print(f"Hind käibemaksuga on: {hind_kaibemaksuga}")

#arvuta_käibemaks_lambda() funktsiooni kasutamine
hind = float(input("Sisesta hind: "))
hind_k_l = arvuta_käibemaks_lambda(hind)
print(f"Hind käibemaksuga (lambda) on: {hind_k_l}")

opilased = [("Mari", 17), ("Juku", 15), ("Anu", 16)]
print(sorted(opilased, key=lambda o: o[1]))
print(max(opilased, key=lambda o: o[1]))

