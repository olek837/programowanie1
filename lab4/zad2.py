ceny=[]
produkty=[]
x = int(input("podaj liczbę produktów: "))
for i in range(1,x+1):
    y = input("podaj nazwę" +str(i)+ "produktu: ")
    produkty.append(y)
    cena = int(input("podaj cenę"+str(i)+"produktu: "))
    ceny.append(cena)
for produkt,liczba in enumerate(produkty,start=1):
      print(liczba,produkt)
for produkt,cena in zip(produkty,ceny):
      print(produkt,cena)
print("suma cen:", sum(ceny))
x = max(ceny)
for produkt,cena in zip(produkty,ceny):
     if cena ==x:
          print(produkt,cena)