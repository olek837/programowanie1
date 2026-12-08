import numpy as np
while True:
    ceny =[]
    x = int(input("podaj liczbę produktów: "))
    if x<=0:
        print("liczba produktów musi być większa niż 0")
    else:
        for i in range(1,x+1):
            while True:
                cena = float(input("podaj cenę"+str(i)+"produktu: "))
                if cena <0:
                    print("cena musi być większa niż 0")
                else:
                    ceny.append(cena)
                    break
        break
tablica = np.array(ceny)
while True:
    rabat = float(input("podaj procentowy rabat: "))
    if rabat <0 or rabat >100:
        print("rabat musi być liczbą z zakresu 0-100")
    else:
        break

po_rabacie = tablica*(1-rabat/100)
print("łączna wartość produktów przed rabatem: ",np.sum(tablica))
print("łączna wartość produktów po rabacie: ",np.sum(po_rabacie))
nowa = [x for x in po_rabacie if x>100]
print("produkty po rabacie, których cena jest większa niż 100: ",nowa)
