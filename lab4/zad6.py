import matplotlib.pyplot as plt
liczba = int(input('podaj liczbę studentów: '))
oceny = []
punkty = []
nazwiska = []
for i in range(1,liczba +1):
    nazwisko = input("podaj"+str(i)+ "nazwisko: ")
    nazwiska.append(nazwisko)

   
    while True:
        punkt = int(input("podaj "+str(i)+" punkty: "))
        if punkt >=0 and punkt <=100:
            break
        else:
            print("niepoprawna liczba pkt")
            continue
    punkty.append(punkt)
    if punkt >= 0 and punkt <= 49:
        oceny.append(2)   
    elif punkt >= 50 and punkt <= 59:
        oceny.append(3)
    elif punkt >= 60 and punkt <= 69:
        oceny.append(3.5)
    elif punkt >= 70 and punkt <= 79:
        oceny.append(4)
    elif punkt >= 80 and punkt <= 89:
        oceny.append(4.5)
    elif punkt >= 90 and punkt <= 100:
        oceny.append(5)
print("średnia ocen: ",sum(oceny)/len(oceny))
zdali =[z for z in oceny if z >=3]
print("liczba zdających: ",len(zdali))
plt.title("Oceny studentów")
plt.xlabel("Nazwiska")
plt.ylabel("Oceny")
plt.bar(nazwiska,oceny)
plt.show()