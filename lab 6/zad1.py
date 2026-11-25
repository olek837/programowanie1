import pandas as pd
import matplotlib.pyplot as plt

# Wczytanie danych
df = pd.read_csv("magazyny.csv")

print(df.columns)
print(df.head())

# Wybór potrzebnych kolumn
df = df[['magazyn', 'miasto', 'wojewodztwo', 'produkty']]

print("Liczba magazynów:", len(df))

# Sortowanie malejąco
df = df.sort_values(by='produkty', ascending=False)

# TOP 5 magazynów
top5 = df.head(5)
print(top5[['magazyn', 'miasto', 'produkty']])

# Suma produktów
suma = df['produkty'].sum()
print("Suma produktów:", suma)

# TOP 10 magazynów
top10 = df.head(10)

# Odpowiedzi na pytania
print("Największy magazyn:")
print(top5[['magazyn', 'produkty']].head(1))

różnica = top5['produkty'].iloc[0] - top5['produkty'].iloc[4]
print("Różnica między pierwszym a piątym:", różnica)

# Wykres poziomy
plt.barh(top10['magazyn'], top10['produkty'])
plt.title('TOP 10 magazynów')
plt.xlabel('Liczba produktów')
plt.ylabel('Magazyn')
plt.tight_layout()
plt.show()