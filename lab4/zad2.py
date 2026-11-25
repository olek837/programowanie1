produkty=[]
ceny=[]
x=int(input("Podaj liczbę produktów: "))
for i in range(1,x+1):
    produkt=input("podaj "+str(i)+" produkt: ")
    produkty.append(produkt)
    cena=int(input("cena: "))
    ceny.append(cena)
for numer,produkt in enumerate(produkty,start=1):
    print(numer,produkt)
print("====CENNIK====")
for produkt,cenu in zip(produkty,ceny):
    print(produkt,cenu)
print("suma cen",sum(ceny))
x=max(ceny)
y=ceny.index(x)
print("najdroższy produkt: ",produkty[y]," - ",x)