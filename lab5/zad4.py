import pandas as pd
import matplotlib.pyplot as plt
nazwiska = []
punkty=[]
while True:
    x = int(input("podaj liczbę studentów: "))
    if x<=0:
        print("liczba studentów musi być większa niż 0")
    else:
        for i in range(1,x+1):
            nazwisko= input("podaj nazwisko "+str(i)+" studenta: ")
            nazwiska.append(nazwisko)
            while True:
                punkt  = float(input("podaj punkty "+str(i)+" studenta: "))
                if punkt <0 or punkt >100:
                    print("punkty muszą być liczbą z zakresu 0-100")
                else:
                    punkty.append(punkt)
                    break
        break
słownik = {"nazwisko": nazwiska, "punkt": punkty}
df = pd.DataFrame(słownik)
def ocena(punkt):
    if punkt >= 0 and punkt <=49:
        return 2
    elif punkt >= 50 and punkt <=59:
        return 3
    elif punkt >= 60 and punkt <=69:
        return 3.5
    elif punkt >= 70 and punkt <=79:
        return 4
    elif punkt >= 80 and punkt <=89:
        return 4.5
    elif punkt >= 90 and punkt <=100:
        return 5
df["ocena"]= df["punkt"].apply(ocena)
print(df)
print("średnia ocen: ", df["ocena"].mean())
print("studenci którzy zdali: ", len(df[df["ocena"]>2]))
print("sortowanie według pkt:", df.sort_values(by = "punkt",ascending=False))
plt.bar(df["nazwisko"], df["ocena"])
plt.xlabel("Nazwiska")
plt.ylabel("Oceny")
plt.title("Oceny studentów")
plt.show()