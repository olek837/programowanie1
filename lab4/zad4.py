warsztat_python = set()
warsztat_ai = set()
while True:
    print("=========MENU=========")
    print("1. zapisz na python")
    print("2. zapisz na AI")
    print("3.wyświetl uczestników")
    print("4.uczestnicy obu warsztatów")
    print('5.wszyscy unikalni uczestnicy')
    print("0.zakończ")
    x = int(input("wybierz opcję: "))
    if x==1:
        imie = input("podaj imię")
        nazwisko = input("podaj nazwisko")
        warsztat_python.add((imie,nazwisko))
    elif x==2:
        imie = input("podaj imię")
        nazwisko = input("podaj nazwisko")
        warsztat_ai.add((imie,nazwisko))
    elif x==3:
        print("uczestnicy warsztatów z Pythona: ",warsztat_python)
        print("uczestnicy warsztatów z AI: ",warsztat_ai)
    elif x==4:
        print("uczestnicy obu warsztatów:", warsztat_python & warsztat_ai)
    elif x==5:
        print("wszyscy unikalni uczestnicy:", warsztat_python | warsztat_ai)
    elif x==0:
        break
    else:
        print("wybrałeś złą opcję")