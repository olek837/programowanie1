import pandas as pd
import matplotlib.pyplot as plt

# Wczytanie danych
df = pd.read_csv("magazyny.csv")

print(df.columns)

# Wybór potrzebnych kolumn
df = df[['magazyn', 'miasto', 'wojewodztwo', 'produkty']]

# Pobranie danych od użytkownika
województwo = input("Podaj województwo: ")
minimum = int(input("Podaj minimalną liczbę produktów: "))

# Filtrowanie danych
wynik = df[(df['wojewodztwo'] == województwo) & (df['produkty'] >= minimum)]

# Sortowanie malejąco
wynik = wynik.sort_values(by='produkty', ascending=False)

# Wyświetlenie znalezionych magazynów
print(wynik[['magazyn', 'miasto', 'produkty']])

# Liczba znalezionych magazynów
print("Liczba magazynów:", len(wynik))

# Suma produktów
suma = wynik['produkty'].sum()
print("Suma produktów:", suma)

# Sprawdzenie, czy znaleziono magazyny
if len(wynik) > 0:

    # Magazyn z największą liczbą produktów
    print("Magazyn z największą liczbą produktów:")
    print(wynik[['magazyn', 'miasto', 'produkty']].head(1))

    # Maksymalnie 5 magazynów
    top5 = wynik.head(5)

    # Wykres poziomy
    plt.barh(top5['magazyn'], top5['produkty'])
    plt.title('Magazyny spełniające warunki')
    plt.xlabel('Liczba produktów')
    plt.ylabel('Magazyn')
    plt.tight_layout()
    plt.show()

else:
    print("Nie znaleziono magazynów spełniających warunki.")