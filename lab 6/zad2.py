import pandas as pd
import matplotlib.pyplot as plt

# Wczytanie danych
df = pd.read_csv("klienci (3).csv")

print(df.columns)
print("Liczba klientów:", len(df))

# Wybór potrzebnych kolumn
df = df[['klient', 'miasto', 'wojewodztwo', 'zamowienia']]

# Sortowanie malejąco
df = df.sort_values(by='zamowienia', ascending=False)

# TOP 5 klientów
print(df[['klient', 'miasto', 'zamowienia']].head(5))

# Suma zamówionych sztuk
suma = df['zamowienia'].sum()
print("Suma zamówionych sztuk:", suma)

# Obliczenie udziału procentowego
df['udzial_procent'] = df['zamowienia'] / suma * 100

print(df[['klient', 'miasto', 'zamowienia', 'udzial_procent']].head(5).round(2))

# TOP 10 klientów
top10 = df.head(10)

# Dane do wykresu kołowego
suma_top10 = top10['zamowienia'].sum()
pozostali = suma - suma_top10

# Odpowiedzi na pytania
print("Klient zamawiający najwięcej:")
print(df[['klient', 'zamowienia']].head(1))

procent_top10 = suma_top10 / suma * 100
print("Udział TOP 10:", round(procent_top10, 2), "%")

# Wykres słupkowy pionowy
plt.bar(top10['klient'], top10['zamowienia'])
plt.title('TOP 10 klientów')
plt.xlabel('Klient')
plt.ylabel('Liczba zamówionych sztuk')
plt.xticks(rotation=90)
plt.tight_layout()

# Drugi wykres – kołowy
plt.figure()
plt.pie(
    [suma_top10, pozostali],
    labels=['TOP 10', 'Pozostali'],
    autopct='%1.2f%%'
)
plt.title('Udział TOP 10 klientów')
plt.tight_layout()

# Wyświetlenie obu wykresów
plt.show()