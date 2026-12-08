x = int(input("podaj liczbę pomiarów: "))
lista=[]
for i in range(1,x+1):
    y = int(input("podaj"+str(i)+"pomiar: "))
    lista.append(y)
nowa = [i for i in lista if i>50]
print("pomiary alarmowe: ",nowa)
print("pomiary pomnożone przez 2:",[z*2 for z in lista])
print("czy wystąpił alram: ",any(i>50 for i in lista))
print("czy wszystkie pomiary są prawidłowe?",all(i<=50 for i in lista))