import string
# Importuje moduł string, żeby mieć gotowe litery, cyfry i znaki specjalne.
# (Dodane, bo bez tego nie było by z czego robić hasła.)

import random
# Importuje moduł random do losowania i mieszania znaków.
# (Dodane, bo hasło ma byc losowe a nie ciągle takie same.)


def generuj_haslo(dlugosc, czy_znaki_specjalne):
    # Tworzy funkcje do generowania hasła.
    # (Zmienione na funkcje, żeby nie pisać tego samego kodu kilka razy.)

    if dlugosc <= 0:
        # Sprawdza czy długość hasła ma sens.
        # (Dodane zabezpieczenie, żeby nie robiło pustego hasła.)

        return "Długość hasła musi być większa od zera."
        # Kończy funkcje i oddaje komunikat.
        # (Dodane, żeby program wiedział ze coś jest nie tak.)

    pula_znakow = string.ascii_letters + string.digits
    # Tworzy podstawową pule znaków: litery i cyfry.
    # (Zmienione z samych liter, bo hasło wtedy jest troche lepsze.)

    if czy_znaki_specjalne:
        # Sprawdza czy użytkownik chce znaki specjalne.
        # (Dodane, bo takie było wymaganie w zadaniu.)

        pula_znakow += string.punctuation
        # Dodaje znaki specjalne do puli.
        # (Dodane, żeby przy True mogły wpadać np. !, ?, @.)

    haslo_lista = []
    # Tworzy pustą liste na znaki hasła.
    # (Dodane, bo łatwiej najpierw zbierać znaki osobno, a potem je złączyć.)

    for i in range(dlugosc):
        # Pętla robi sie tyle razy, ile znaków ma mieć hasło.
        # (Dodane, żeby długość była zależna od tego co wpisze użytkownik.)

        znak = random.choice(pula_znakow)
        # Losuje jeden znak z puli.
        # (Dodane, żeby każdy znak był brany przypadkowo.)

        haslo_lista.append(znak)
        # Dopisuje znak do listy.
        # (Dodane, żeby budować hasło krok po kroku.)

    random.shuffle(haslo_lista)
    # Miesza kolejność znaków w liście.
    # (Dodane specjalnie, bo w treści zadania było żeby na końcu wymieszać.)

    haslo = "".join(haslo_lista)
    # Łączy liste znaków w jeden napis.
    # (Dodane, bo lista to jeszcze nie gotowe hasło.)

    return haslo
    # Zwraca gotowe hasło z funkcji.
    # (Dodane, żeby wynik dało sie potem wyświetlić albo zapisać.)


while True:
    # Uruchamia program w pętli bez końca.
    # (Dodane, żeby można było generowac nowe hasła bez wyłączania programu.)

    dlugosc_hasla = int(input("Podaj długość hasła: "))
    # Pyta użytkownika o długość hasła.
    # (Dodane, żeby długość nie była wpisana na stałe w kodzie.)

    wybor = input("Czy dodać znaki specjalne? (tak/nie): ").strip().lower()
    # Pyta czy dodać znaki specjalne.
    # (Dodane, żeby użytkownik sam wybierał jaki typ hasła chce.)
    # strip() usuwa spacje, a lower() zamienia litery na małe.

    if wybor == "tak":
        # Sprawdza czy użytkownik wpisał "tak".
        # (Dodane, żeby zamienić odpowiedź tekstową na wartość logiczną.)

        czy_znaki = True
        # Ustawia wartość True.
        # (Dodane, bo funkcja przyjmuje True albo False, a nie zwykły tekst.)

    else:
        # Jeśli użytkownik nie wpisał "tak".
        # (Dodane, żeby była też druga opcja.)

        czy_znaki = False
        # Ustawia wartość False.
        # (Dodane, żeby funkcja wiedziała że ma nie dodawać znaków specjalnych.)

    haslo = generuj_haslo(dlugosc_hasla, czy_znaki)
    # Wywołuje funkcje i zapisuje wynik do zmiennej hasło.
    # (Dodane, żeby oddzielić generowanie hasła od reszty programu.)

    print("Wygenerowane hasło:", haslo)
    # Pokazuje wygenerowane hasło.
    # (Dodane, bo bez tego użytkownik by nie zobaczył wyniku.)

    dalej = input("Czy chcesz wygenerować nowe hasło? (tak/nie): ").strip().lower()
    # Pyta czy chcesz zrobić następne hasło.
    # (Dodane, żeby program nie kończył sie od razu po jednym razie.)

    if dalej == "nie":
        # Sprawdza czy użytkownik chce zakończyć program.
        # (Dodane, żeby można było normalnie wyjść z pętli.)

        print("Koniec programu.")
        # Pokazuje komunikat końcowy.
        # (Dodane, żeby było wiadomo że program już sie zamyka.)

        break
        # Przerywa pętle while True i kończy program.
        # (Dodane, bo bez tego program leciał by w nieskończoność.)