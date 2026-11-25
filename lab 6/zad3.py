import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Wczytanie obu plików
df = pd.read_csv("klienci (3).csv")
kf = pd.read_csv("magazyny.csv")

# Wybór potrzebnych kolumn
K_wyb_kol = df[['wojewodztwo', 'zamowienia']]
M_wyb_kol = kf[['wojewodztwo', 'produkty']]

# Grupowanie według województw
k_grup = K_wyb_kol.groupby('wojewodztwo').sum()
m_grup = M_wyb_kol.groupby('wojewodztwo').sum()

# Połączenie tabel
połączenie = pd.merge(k_grup, m_grup, on='wojewodztwo')

# Obliczenie różnicy
połączenie['roznica'] = połączenie['produkty'] - połączenie['zamowienia']

# Sortowanie rosnąco
połączenie = połączenie.sort_values(by='roznica', ascending=True)

print(połączenie)
print("Liczba województw:", len(połączenie))

# Odpowiedzi na pytania
print("Województwo z najmniejszą różnicą:")
print(połączenie.head(1))

ujemne = połączenie[połączenie['roznica'] < 0]
print("Liczba województw z niedoborem produktów:", len(ujemne))

# Przygotowanie pozycji słupków
x = np.arange(len(połączenie))
szerokość = 0.4

# Pierwszy wykres – słupki obok siebie
plt.bar(x - 0.2, połączenie['zamowienia'], width=szerokość, label='Zamówienia')
plt.bar(x + 0.2, połączenie['produkty'], width=szerokość, label='Produkty')

plt.xticks(x, połączenie.index, rotation=90)
plt.legend()
plt.title('Produkty i zamówienia według województw')
plt.xlabel('Województwo')
plt.ylabel('Liczba sztuk')
plt.tight_layout()

# Drugi wykres – różnica
plt.figure()
plt.barh(połączenie.index, połączenie['roznica'])
plt.title('Różnica między produktami a zamówieniami')
plt.xlabel('Różnica w liczbie sztuk')
plt.ylabel('Województwo')
plt.tight_layout()

# Wyświetlenie obu wykresów
plt.show()