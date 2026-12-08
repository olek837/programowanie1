lista =[]
x  = int(input("podaj liczbę pomiarów: "))    
for i in range(1,x+1):
    y = int(input("podaj "+str(i)+" pomiar: "))
    lista.append(y)
print(lista[0])
print(lista[-1])
print(lista[:3])
print(lista[-3:])
print(lista[::2])
print(lista[::-1])
kopia = lista.copy()
kopia[0] = 0
print(kopia)
print(lista)