# Na podstawie zadania z lekcji 5 (operacje na koncie, sprzedaż/zakup itp.) należy zaimplementować poniższą część:
# Saldo konta oraz magazyn mają zostać zapisane do pliku tekstowego, a przy kolejnym uruchomieniu programu ma zostać odczytany.
# Zapisać należy również historię operacji (przegląd), która powinna być rozszerzana przy każdym kolejnym uruchomieniu programu.

from utils import (
    wczytaj_saldo,
    wyswietl_menu,
    komenda_saldo,
    wczytaj_magazyn,
    komenda_lista,
    komenda_konto,
    komenda_sprzedaz,
    komenda_zakup,
    komenda_magazyn,
    komenda_przeglad,
    wczytaj_historie,
    zapisz_historie,
)

saldo = wczytaj_saldo()
magazyn = wczytaj_magazyn()
historia = wczytaj_historie()

zapisz_historie("(i) LOGOWANIE")

while True:
    wyswietl_menu()
    komenda = input("Wpisz komendę (bez polskich znakow): ").upper()
    zapisz_historie(komenda)

    if komenda == "KONIEC":
        print("Koniec programu.")
        zapisz_historie("(i) WYLOGOWANIE")
        break

    elif komenda == "KONTO":
        komenda_konto()

    elif komenda == "SALDO":
        komenda_saldo(saldo)

    elif komenda == "LISTA":
        komenda_lista(magazyn)

    elif komenda == "SPRZEDAZ":
        komenda_sprzedaz(magazyn)

    elif komenda == "ZAKUP":
        komenda_zakup(magazyn)

    elif komenda == "MAGAZYN":
        komenda_magazyn(magazyn)

    elif komenda == "PRZEGLAD":
        komenda_przeglad()

    else:
        print(f"Podałeś błędną komendę: '{komenda}'")