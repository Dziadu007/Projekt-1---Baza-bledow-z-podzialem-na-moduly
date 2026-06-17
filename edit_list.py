# Z M I E N N E 

import edit_text


def priorytet():

    while True:
        print('  Prosze nadać priorytet. Aby przerwać wpisz  - 0 -')
        print(' '*40,'- 1 - niski')
        print(' '*40,'- 2 - średni')
        print(' '*40,'- 3 - wysoki')
        p=input('\n'+' '*43 )
        if p=='1': 
            pr='niski'
            break
        elif p=='2': 
            pr='średni'
            break
        elif p=='3': 
            pr='wysoki'
            break
        else:
            print('BŁĄD')
    
    return pr
    
#------------------------------------------------------------------------------------------------------   

def status():
    while True:
        print('  Prosze nadać status. Aby przerwać wpisz  - 0 -')
        print(' '*40,'- 1 - nowy')
        print(' '*40,'- 2 - otwarty')
        print(' '*40,'- 3 - w trakcie')
        print(' '*40,'- 4 - zamknięty')
        s=input('\n'+' '*43 )
        if s=='1': 
            st='nowy'
            break
        elif s=='2': 
            st='otwarty'
            break
        elif s=='3': 
            st='w trakcie'
            break
        elif s=='4':
            st='zamknięty'
            break
        elif s=='0':
            return
        else:
            print('BŁĄD')
            continue
    
    return st

#------------------------------------------------------------------------------------------------------   

def reporter():
    while True:
        print('\n  Prosze podac nowe dane identyfikacyjne (np. imie i nazwisko lub  nick)  zgłaszającego')
        repo=input('\n  Nowy reporter : '.rjust(30)).strip()
        if repo =='':
            continue
        elif repo =='0':
            return   
        else:
            return repo.title()

#------------------------------------------------------------------------------------------------------   

def tytul():

    while True:
        print('\n  Prosze podac nowy tytuł. Aby przerwać wpisz - 0 -')
        tyt=input('\n  Nowy tytuł : '.rjust(30)).strip()
        if tyt=='':
            continue
        elif tyt=='0':
            return       
        else:
            return tyt.capitalize()
        
#------------------------------------------------------------------------------------------------------   

def opis(nr,zmiana_opisu=False,):


    plik_nazwa = f'files/{nr:04}.txt'
    with open(plik_nazwa, 'r', encoding='utf-8') as plik:
        linie = plik.readlines()

    linia_opisu = linie[10]
    edit_text.tekst(linia_opisu)
#    print('Opis :'.rjust(10))
#    print(textwrap.fill(linia_opisu, width=80,initial_indent=" " * 21,subsequent_indent=" " * 21))
    
    if zmiana_opisu:
        while True:
            print('\n  Prosze podac nowy opis. Aby przerwać wpisz - 0 -')
            nowy_opis = input('\n  Nowy opis :\n  ').strip()
            if nowy_opis == '':
                continue
            elif nowy_opis == '0':
                return       
            else:
                return nowy_opis.capitalize()
    
# Z M I E N N E 

import edit_text


def priorytet():

    while True:
        print('  Prosze nadać priorytet. Aby przerwać wpisz  - 0 -')
        print(' '*40,'- 1 - niski')
        print(' '*40,'- 2 - średni')
        print(' '*40,'- 3 - wysoki')
        p=input('\n'+' '*43 )
        if p=='1': 
            pr='niski'
            break
        elif p=='2': 
            pr='średni'
            break
        elif p=='3': 
            pr='wysoki'
            break
        else:
            print('BŁĄD')
    
    return pr
    
#------------------------------------------------------------------------------------------------------   

def status():
    while True:
        print('  Prosze nadać status. Aby przerwać wpisz  - 0 -')
        print(' '*40,'- 1 - nowy')
        print(' '*40,'- 2 - otwarty')
        print(' '*40,'- 3 - w trakcie')
        print(' '*40,'- 4 - zamknięty')
        s=input('\n'+' '*43 )
        if s=='1': 
            st='nowy'
            break
        elif s=='2': 
            st='otwarty'
            break
        elif s=='3': 
            st='w trakcie'
            break
        elif s=='4':
            st='zamknięty'
            break
        elif s=='0':
            return
        else:
            print('BŁĄD')
            continue
    
    return st

#------------------------------------------------------------------------------------------------------   

def reporter():
    while True:
        print('\n  Prosze podac nowe dane identyfikacyjne (np. imie i nazwisko lub  nick)  zgłaszającego')
        repo=input('\n  Nowy reporter : '.rjust(30)).strip()
        if repo =='':
            continue
        elif repo =='0':
            return   
        else:
            return repo.title()

#------------------------------------------------------------------------------------------------------   

def tytul():

    while True:
        print('\n  Prosze podac nowy tytuł. Aby przerwać wpisz - 0 -')
        tyt=input('\n  Nowy tytuł : '.rjust(30)).strip()
        if tyt=='':
            continue
        elif tyt=='0':
            return       
        else:
            return tyt.capitalize()
        
#------------------------------------------------------------------------------------------------------   

def opis(nr,zmiana_opisu=False,):


    plik_nazwa = f'files/{nr:04}.txt'
    with open(plik_nazwa, 'r', encoding='utf-8') as plik:
        linie = plik.readlines()

    linia_opisu = linie[10]
    edit_text.tekst(linia_opisu)
#    print('Opis :'.rjust(10))
#    print(textwrap.fill(linia_opisu, width=80,initial_indent=" " * 21,subsequent_indent=" " * 21))
    
    if zmiana_opisu:
        while True:
            print('\n  Prosze podac nowy opis. Aby przerwać wpisz - 0 -')
            nowy_opis = input('\n  Nowy opis :\n  ').strip()
            if nowy_opis == '':
                continue
            elif nowy_opis == '0':
                return       
            else:
                return nowy_opis.capitalize()
    