import pandas as pd
produkty = ["Mysz", "Klawiatura", "Monitor", "Podkladka"]
ceny = [50, 120, 650, 30]
ilosci = [10, 5, 3, 20]
słownik = {"Produkt": produkty, "Cena": ceny, "Ilość": ilosci}
df = pd.DataFrame(słownik)
df["wartość"] = df["Cena"]*df["Ilość"]
wartość_łączna = df["wartość"].sum()
print("Wartość łączna produktów wynosi: ", wartość_łączna)
średnia_cena = df["Cena"].mean()
print("Średnia cena produktów wynosi: ", średnia_cena)
warunek_tabela = df[df["Cena"]>100]
print("produkty których cena przekracza 100: ",warunek_tabela["Produkt"])
print(df)
