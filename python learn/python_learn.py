#alla 7-tasuta
#7-17-5 euro
#18-64-10 euro
#65 ja vanemad-6 euro
vanus=int(input("Sisesta vanus: "))
if vanus < 7:
    print("Pilet on tasuta.")
elif vanus <= 17:
    print("Maksab 5 euro.")
elif vanus <= 64:
    print("Maksab 10 euro.")
else:
    print("Maksab 6 euro.")

number1=int(input("sisesta number1: "))
number2=int(input("sisesta number2: "))
number3=int(input("sisesta number3: "))
if number1==number2==number3:
    print("võrsed")
elif number1 >= number2 and number1 >= number3:
    print("suurim on",number1)
elif number2 >= number1 and number2 >= number3:
    print("suurim on",number2)
else:
    print("suurim on",number3)

#kui ostusumma on vähemalt 100 euro, siis soodustus 20%
#kui ostusumma on vähemalt 50 euro, siis soodustus 10%
#muul juhul soodustustus 0
ostusumma = float(input("sisesta ostusumma: "))
klient = input("kas olete püsiklient?(jah või ei): ")
if klient == "jah" and ostusumma >= 100:
    hind = ostusumma * 0.8
elif ostusumma >= 50:
    hind = ostusumma * 0.9
else:
    hind = ostusumma
print("hind:", round(hind, 2))

a = float(input("sisesta a: "))
b = float(input("sisesta b: "))
c = float(input("sisesta c: "))
if a <= 0 or b<= 0 or c <= 0 or a+b <= c or a+c <= b or c+b <= a:
    print("ei ole")
elif a==b==c:
    print("võrd")
elif a==b or a==c or b==c:
    print("võrdhaarne")
else:
    print("eri")

try:
    kasutajanimi = input("sisesta kasutajanimi: ")
    parool = input("sisesta parool: ")
    vanus = int(input("sisesta vanus: "))
    if kasutajanimi == "admin" and parool == "12345" and vanus >=18:
        print("sisselogitud")
    elif kasutajanimi != "admin":
        print("kasutajanimi on vale")
    elif parool != "12345":
        print("parool on vale")
    else:
        print("sa ei ole täiskasvanud")

except:
    print("error")

