import numpy as np
while True:
    x = int(input("podaj liczbę pomiarów: "))
    lista = []
    if x <=0:
        print("Liczba pomiarów musi być większa niż 0. Spróbuj ponownie.")
    else:
        for i in range(1,x+1):
            pomiar = float(input("podaj"+str(i)+"pomiar: "))
            lista.append(pomiar)
        break
x =np.array(lista)
y = np.mean(x)
print("Średnia z podanych pomiarów wynosi: ",y)
minimum = np.min(x)
print("Minimalna wartość z podanych pomiarów wynosi: ",minimum)
maximum = np.max(x)
print("Maksymalna wartość z podanych pomiarów wynosi: ",maximum)   
roztep = maximum - minimum
print("Rozstęp z podanych pomiarów wynosi: ",roztep)
print(x)