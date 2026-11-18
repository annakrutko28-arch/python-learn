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
