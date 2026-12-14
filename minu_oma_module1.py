
def summa_ja_kurrutis(a: int, b: int) -> tuple:
    """
    Funktsioon tagastab kahe arvu summa.
    a: int - esimene arv
    b: int - teine arv 
    return: int - kahe arvu summa
    """
    summa = a + b
    korrutis = a * b
    return summa, korrutis

KÄIBEMAKS=0.24
def arvuta_käibemaks() -> float:
    """
    Funktsioon tagastab hind käibemaksuga.
    return: float - hind käibemaksuga
    """
    hind=float(input("Sisesta hind: "))
    hind_kaibemaksuga=hind*(1+KÄIBEMAKS)
    return hind_kaibemaksuga
#anonümsed funktsioonid ehk lamba funktsioonid
arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)
 
def faktorial(n: int) -> int:
    """
    Funktsioon tagastab arvu n faktoriaali.
    n: int - arv, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n < 0:
        raise ValueError("Faktoriaal on defineeritud ainult mittnegatiivsete arvude jaoks.")
    tulemus = 1
    for i in range(2, n + 1):
        tulemus *= i
    return tulemus
#rekursioon
def faktorial_rekurssioon(n: int) -> int:
    """
    Funktsioon tagastab arvu n faktoriaali rekursiivselt.
    n: int - arv, mille fakroriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n == 0:
        return 1 
    return n * faktoial_rekurssioon(n - 1)

