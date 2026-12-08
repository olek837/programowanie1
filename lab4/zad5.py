def wyświetl_menu():
  print("====MENU====")
  print("1.dodawanie")
  print("2.odejmowanie")
  print("3.mnożenie")
  print("4.dzielenie")
  print("5.potęgowanie")
  print("6.średnia")
  print("0.zakończ")
def dodawanie(a,b):
  return a+b
def odejmowanie(a,b):
  return a-b
def mnożenie(a,b):
    return a*b
def dzielenie(a,b):
    if b==0:
        return "Nie można dzielić przez 0"
    else:
        return a/b
def potęgowanie(a,b):
    return a**b
def średnia(lista):
   return sum(lista)/len(lista)
def main():
    while True:
     wyświetl_menu()
     x = int(input("wybierz opcję: "))
     if x==1:
        a = float(input("podaj pierwszą liczbę: "))
        b = float(input("podaj drugą liczbę: "))
        print("Wynik dodawania:", dodawanie(a ,b))
     elif x==2:
        a = float(input("podaj pierwszą liczbę: "))
        b = float(input("podaj drugą liczbę: "))
        print("Wynik odejmowania:", odejmowanie(a ,b))
     elif x==3:
        a = float(input("podaj pierwszą liczbę: "))
        b = float(input("podaj drugą liczbę: "))
        print("Wynik mnożenia:", mnożenie(a ,b))
     elif x==4:
        a = float(input("podaj pierwszą liczbę: "))
        b = float(input("podaj drugą liczbę: "))
        print("Wynik dzielenia:", dzielenie(a ,b))
     elif x==5:
        a = float(input("podaj pierwszą liczbę: "))
        b = float(input("podaj drugą liczbę: "))
        print("Wynik potęgowania:", potęgowanie(a ,b))
     elif x==6:
        lista = []
        n = int(input("podaj liczbę elementów: "))
        for i in range(1, n + 1):
            element = float(input(f"podaj {i}. liczbę: "))
            lista.append(element)
        print("Wynik średniej:", średnia(lista))
     elif x==0:
        break
     else:
        print("Niepoprawny wybór")
main()