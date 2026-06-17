# P L I K   E D Y C J I 

import datetime


'''
            plik_nazwa = f'{nr:04}.txt'

            # 1. Wczytaj linie z pliku
            with open(plik_nazwa, 'r', encoding='utf-8') as plik:
            linie = plik.readlines()

            # 2. Zmień konkretną linię (np. tytuł na nowy)
            nowy_tytul = "Zaktualizowany tytuł"
            linie[1] = nowy_tytul + '\n'  # indeks 1 = druga co_zmieniono

            # 3. Zapisz z powrotem cały plik
            with open(plik_nazwa, 'w', encoding='utf-8') as plik:
            plik.writelines(linie)

'''

def plik_opisu(nr,co_zmieniono,zmieniono_na):
    
    mapa_lini = {
        'title':{'linijka':7,'n':'tytul','odstep':8},
        'severity':{'linijka':3,'n':'priorytet','odstep':5},
        'status':{'linijka':2,'n':'status','odstep':7},
        'reporter':{'linijka':5,'n':'reporter','odstep':5},
        'opis':{'linijka':10,'n':'opis','odstep':0}
    }
  
    linia_zmiany=mapa_lini.get(co_zmieniono)

    plik_nazwa = f'files/{nr:04}.txt'
    with open(plik_nazwa, 'r', encoding='utf-8') as plik:
        linie = plik.readlines()

    zmieniona_linia=linie[linia_zmiany['linijka']]
    if co_zmieniono == 'opis':
        linie[linia_zmiany['linijka']]=f'{zmieniono_na}\n'
    else:
        linie[linia_zmiany['linijka']]=f'{co_zmieniono}:' + ' '*linia_zmiany['odstep'] + f'{zmieniono_na}\n'

    with open(plik_nazwa, 'w', encoding='utf-8') as plik:
        plik.writelines(linie)

    with open(plik_nazwa, 'a', encoding='utf-8') as plik:
        plik.write('\n-----------------------------\n')
        plik.write(f'{datetime.datetime.now().strftime("%Y-%m-%d    %H:%M:%S")}\n')
        plik.write(f"Zmieniono {linia_zmiany['n']}.\n")
        if co_zmieniono == 'opis':
            plik.write(f'Było:\n{zmieniona_linia}\n')
            plik.write(f'zmieniono na:\n{zmieniono_na}\n')
        else:
            plik.write(f'Było:          {zmieniona_linia}\n')
            plik.write(f'zmieniono na:  {co_zmieniono}:' + ' '*linia_zmiany['odstep'] + f'{zmieniono_na}\n')
           

# P L I K   E D Y C J I 

import datetime


'''
            plik_nazwa = f'{nr:04}.txt'

            # 1. Wczytaj linie z pliku
            with open(plik_nazwa, 'r', encoding='utf-8') as plik:
            linie = plik.readlines()

            # 2. Zmień konkretną linię (np. tytuł na nowy)
            nowy_tytul = "Zaktualizowany tytuł"
            linie[1] = nowy_tytul + '\n'  # indeks 1 = druga co_zmieniono

            # 3. Zapisz z powrotem cały plik
            with open(plik_nazwa, 'w', encoding='utf-8') as plik:
            plik.writelines(linie)

'''

def plik_opisu(nr,co_zmieniono,zmieniono_na):
    
    mapa_lini = {
        'title':{'linijka':7,'n':'tytul','odstep':8},
        'severity':{'linijka':3,'n':'priorytet','odstep':5},
        'status':{'linijka':2,'n':'status','odstep':7},
        'reporter':{'linijka':5,'n':'reporter','odstep':5},
        'opis':{'linijka':10,'n':'opis','odstep':0}
    }
  
    linia_zmiany=mapa_lini.get(co_zmieniono)

    plik_nazwa = f'files/{nr:04}.txt'
    with open(plik_nazwa, 'r', encoding='utf-8') as plik:
        linie = plik.readlines()

    zmieniona_linia=linie[linia_zmiany['linijka']]
    if co_zmieniono == 'opis':
        linie[linia_zmiany['linijka']]=f'{zmieniono_na}\n'
    else:
        linie[linia_zmiany['linijka']]=f'{co_zmieniono}:' + ' '*linia_zmiany['odstep'] + f'{zmieniono_na}\n'

    with open(plik_nazwa, 'w', encoding='utf-8') as plik:
        plik.writelines(linie)

    with open(plik_nazwa, 'a', encoding='utf-8') as plik:
        plik.write('\n-----------------------------\n')
        plik.write(f'{datetime.datetime.now().strftime("%Y-%m-%d    %H:%M:%S")}\n')
        plik.write(f"Zmieniono {linia_zmiany['n']}.\n")
        if co_zmieniono == 'opis':
            plik.write(f'Było:\n{zmieniona_linia}\n')
            plik.write(f'zmieniono na:\n{zmieniono_na}\n')
        else:
            plik.write(f'Było:          {zmieniona_linia}\n')
            plik.write(f'zmieniono na:  {co_zmieniono}:' + ' '*linia_zmiany['odstep'] + f'{zmieniono_na}\n')
           
