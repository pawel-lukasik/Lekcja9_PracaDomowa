from datetime import datetime

def wczytaj_saldo():
    with open("saldo.txt", "r") as plik:
        zawartosc_pliku = plik.read()
        saldo = float(zawartosc_pliku.strip())
        return saldo

def zapisz_saldo(saldo):
    with open("saldo.txt", "w") as plik:
        plik.write(f"{saldo:.2f}")

def wczytaj_historie():
    with open("historia.txt", "r") as plik:
        zawartosc = plik.readlines()
        return zawartosc

def zapisz_historie(wpis):
    with open("historia.txt", "a") as plik:
        plik.write(f"- {wpis}, {str(datetime.now())}\n")

def wczytaj_magazyn():
    magazyn = {}
    with open("magazyn2.txt", "r") as plik:
        for linia in plik:
            wiersz = linia.strip().replace("[", "").replace("]", "")    # wczytuję wiersz, usuwam ostatni znak nowej linii i nawiasy kwadratowe.
            skladowe = wiersz.split(",")                                                        # wartosci oddzielone przecinkiem wrzucam do listy
            magazyn[skladowe[0]] = [float(skladowe[1]), int(skladowe[2])]                       # dodanie wczytanego towaru do magazynu jako słownik nazwa: [cena, ilosc]
    return(magazyn)

def komenda_konto():
    saldo = wczytaj_saldo()
    print(f"Stan konta wynosi: {saldo:.2f} zł.")

def zapisz_magazyn(magazyn):
    with open("magazyn2.txt", "w") as plik:
        for klucz, wartosc in magazyn.items():
            plik.write(f"{klucz}, {wartosc}\n")

def wyswietl_menu():
    print(90 * "-")
    print(18 * " " + "Witaj w prostym systemie księgowym. Dostępne komendy:")
    print(90 * "-")
    print("""
    - KONTO - wyświetla aktualny stan konta,
    - SALDO - umożliwia dodanie lub odjęcie kwoty z konta,
    - LISTA - wyświetla wszystkie pozycje znajdujące się w magazynie,
    - SPRZEDAZ - sprzedaż towaru,
    - ZAKUP - zakup towaru,
    - MAGAZYN - wyświetla stan magazynu dla konkretnego produktu,
    - PRZEGLAD - wyświetla wszystkie akcje zapisane pod podanymi indeksami,
    - KONIEC - zakończenie programu.
    """)

def komenda_lista(magazyn):
    print(90 * "-")
    print(30 * " " + "Aktualny stan magazynu:")
    print(90 * "-")
    for klucz, wartosc in magazyn.items():
        print(f"- {klucz}, cena: {wartosc[0]:.2f}, liczba sztuk: {wartosc[1]},")

def komenda_saldo(saldo):
    print(f"Stan konta wynosi: {saldo:.2f} zł.")
    operacja = input("Wpisz jedną z dostępnych operacji: 'DODAJ' lub 'ODEJMIJ': ").upper()

    if operacja != "DODAJ" and operacja != "ODEJMIJ":
        print(f"Wpisałeś błędną operację: {operacja}")

    elif operacja == "DODAJ":
        kwota = float(input("Podaj kwotę, którą chesz dodać do salda: "))
        if kwota < 0:
            print("Wpisałeś błędną kwotę!")
        else:
            saldo += kwota
        print(f"Obecnie stan konta wynosi: {saldo:.2f} zł.")
        zapisz_saldo(saldo)

    elif operacja == "ODEJMIJ":
        kwota = float(input("Podaj kwotę, którą chesz odjąć od salda: "))
        if kwota > saldo:                                                   # nie pozwala odjąć więcej niż jest na koncie
            print(f"Brak wystarczających srodkow na koncie!")
        else:
            saldo -= kwota
            print(f"Obecnie stan konta wynosi: {saldo:.2f} zł.")
        zapisz_saldo(saldo)

def komenda_sprzedaz(magazyn):
    saldo = wczytaj_saldo()
    towar = input("Podaj nazwę sprzedawanego produktu: ").upper()
    if towar in magazyn:
        ilosc = int(input("Podaj liczbę sztuk: "))
        if ilosc > magazyn[towar][1]:
            print(f"Nie mamy takiej ilości! Dostępna liczba sztuk to: {magazyn[towar][1]}")
        elif ilosc < 0:
            print("Podałeś błedną ilość!")
        elif ilosc <= magazyn[towar][1]:
            print(f"Sprzedano: {towar}, sztuk: {ilosc}, w cenie {magazyn[towar][0]:.2f} za sztuke.")
            saldo += ilosc * magazyn[towar][0]
            magazyn[towar] = [magazyn[towar][0], magazyn[towar][1] - ilosc]
            if magazyn[towar][1] == 0:
                del magazyn[towar]
    else:
        print(f"Nie ma takiego towaru jak {towar}")
    zapisz_magazyn(magazyn)
    print(f"Saldo po zmianie: {saldo}")
    zapisz_saldo(saldo)

def komenda_zakup(magazyn):
    saldo = wczytaj_saldo()
    towar = input("Podaj nazwę kupowanego produktu: ").upper()
    ilosc = int(input("Podaj ilość kupowanego produktu: "))
    cena = float(input("Podaj cenę za 1 sztukę: "))
    if ilosc < 0:
        print("Podałeś błędną ilość!")
    elif ilosc * cena > saldo:
        print(f"Brak wystarczających srodkow na koncie! Aktualne saldo to: {saldo:.2f} zł.")
    elif towar in magazyn:
        magazyn[towar] = [magazyn[towar][0], magazyn[towar][1] + ilosc]             # dodanie sztuk do istniejącej pozycji
        saldo -= ilosc * cena
        print(f"Zakupiono: {towar}, sztuk: {ilosc}, cena za sztukę: {cena:.2f} zł.")
        zapisz_saldo(saldo)
        zapisz_magazyn(magazyn)
    elif towar not in magazyn:
        magazyn[towar] = [cena, ilosc]                                              # dodanie nowej pozycji w magazynie
        saldo -= ilosc * cena
        print(f"Zakupiono nowy towar: {towar}, sztuk: {ilosc}, cena za sztukę: {cena:.2f} zł.")
        zapisz_saldo(saldo)
        zapisz_magazyn(magazyn)

def komenda_magazyn(magazyn):
    towar = input("Podaj nazwę poszukiwanego towaru: ").upper()
    if towar in magazyn:
        print(
            f"'{towar}' jest w magazynie. Liczba sztuk: {magazyn[towar][1]}. Cena: {magazyn[towar][0]:.2f} zł.")
    else:
        print(f"Nie ma '{towar}' na stanie magazynu. Lista wszystkich produktow dostępna po wpisaniu komenty LISTA.")

def komenda_przeglad():
    historia = wczytaj_historie()
    if historia:
        print(f"W historii jest {len(historia)} wpisy.")
        od = input(f"Podaj indeks OD (od 0 do {len(historia) - 1} lub wciśnij ENTER, aby wyswietlic od poczatku): ")
        do = input(f"Podaj indeks DO (od 1 do {len(historia)} lub wciśnij ENTER, aby wystwielić do końca): ")

        if od == "":  # obsługa przypadkow, kiedy uzytkownik nic nie wpisze
            od = 0
        if do == "":
            do = len(historia)

        if int(od) > int(do):
            print("Błąd! Indeks początkowy jest większy od indeksu końcowego!")

        elif int(od) < 0 or int(od) > len(historia) - 1:
            print(f"Podales bledny indeks 'OD'. Podaj liczbę z przedziału od 0 do {len(historia) - 1}!")

        elif int(do) < 0 or int(do) > len(historia):
            print(
                f"Podałeś błędny indeks 'DO'. Historia zawiera {len(historia)} wpisy. Wpisz liczbę od 1 do {len(historia)}")

        elif int(od) >= 0 and int(do) <= len(historia):  # wydruk historii jesli indeksy sa prawidlowe
            print(90 * "-")
            print(35 * " " + "Historia operacji:")
            print(90 * "-")
            for i in historia[int(od):int(do)]:
                wiersz = i.strip()
                print(wiersz)
    else:
        print("Brak operacji na koncie. Historia jest pusta.")