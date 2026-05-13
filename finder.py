# W Y S Z U K I W A N I E #

import edit_text
import edit_file
import list


def wyszukiwanie():

    rob=[]

    def czolo():
        edit_text.czysc()
        print('W Y S Z U K I W A N I E'.center(100))
        print('-'*100,'\n') 

#------------------------------------------------------------------------------------------------------   
    
    czolo()
    while True:
    
        print('  Dokonaj wyboru :')
        print(' '*30,'- 1 -  wyszukiwanie po nr. Id')
        print(' '*30,'- 2 -  wyszukiwanie po tytule')
        print(' '*30,'- 3 -  wyszukiwanie po statusie')
        print(' '*30,'- 4 -  wyszukiwanie po priorytecie')
        print(' '*30,'- 5 -  wyszukiwanie po reporterze')
        if rob:
            print('\n'+' '*30,'- 6 -  edytuj\n')
        print(' '*30,'- 0 -  przerwij')
        print()
        wyb=input(' '*30+':  ')

        if wyb == '0': return rob

        elif wyb == '1':
            while True:
                print('\n  Proszę podać numer , bądź numery oddzielone znakiem spacji.\n' \
                '  Aby zakończyć wpisz - 0 -\n')
                szukaj=input(' '*20+':').strip()
                if szukaj == '':
                    czolo()
                    print('\n  Nie wprowadzono żadnej wartosci.\n')
                    continue
                elif szukaj == '0': 
                    rob=[]
                    czolo() 
                    break
                else:
                    czolo()
                    try:
                        szukane_id=set(map(int, szukaj.split()))
                        rob=list.lista(nr=szukane_id)    
                    except ValueError:
                        print('  Bląd!!! Wpisz liczby')
                        continue
                    if rob == []:
                        czolo()
                        print('  Niestety brak wyników')
                        continue
                    
####    ####    ####    ####

# Chce tu zrobic zaleznosc zeby nr korych nie ma liscie byly zapisywane do odzielnej listy
# Musze to troche poprawic. Dziala ale trzeba przemyslec czy napewno w tym miejscu.

####    ####    ####    ####
                    
                    brak=szukane_id-set(rob)
                    if brak:
                        print(f'  Niestety nr:',' , '.join(map(str, sorted(brak))),'nie odnaleziono')
                    break
                
                            
        elif wyb == '2':
            while True:
                print('\n  Proszę podaj szukaną frazę lub frazy:\n' \
                '  Aby zakończyć wpisz - 0 -\n')
                szukaj=input(' '*20+':').strip()
                if szukaj=='':
                    czolo()
                    print('\nNie wprowadzono żadnej wartosci.\n')
                    continue
                elif szukaj == '0': 
                    rob=[]
                    czolo()
                    break
                else:
                    czolo()
                    rob=list.lista(sz=szukaj)
                    if rob == []:
                        print('  Niestety brak wyników')
                    break

        elif wyb == '3':
            print('\nProsze wybierz który status Cię interesuje\n')
            print(' '*30,'- 1 -  nowy')
            print(' '*30,'- 2 -  otwarty')
            print(' '*30,'- 3 -  w trakcie')
            print(' '*30,'- 4 -  zamknięty')
            print()
            stat=input(' '*30+':  ').strip()
            if stat == '':
                czolo()
                print('\nNie wprowadzono żadnej wartosci.\n')
                continue
            elif stat in ['1','2','3','4']:
                czolo()
                rob=list.lista(s=int(stat))
            elif stat == '0':
                czolo()
                continue
            else:
                czolo()
                print('\nBłąd !')
                           
        elif wyb == '4':
            print('\nProsze wybierz jaki priorytet Cię interesuje\n')
            print(' '*30,'- 1 -  niski')
            print(' '*30,'- 2 -  średni')
            print(' '*30,'- 3 -  wysoki')
            print()
            pr=input(' '*30+':  ').strip()
            if pr == '':
                czolo()
                print('\nNie wprowadzono żadnej wartosci.\n')
                continue
            elif pr in ['1','2','3']:
                czolo()
                rob=list.lista(p=int(pr))
            elif pr == '0':
                czolo()
                continue
            else:
                czolo()
                print('\nBłąd !')
                          
        elif wyb == '5':
            print('\nProsze wpisac imię, nazwisko bądzi ich części\n')
            r=input(' '*20+':').strip()
            if r == '':
                czolo()
                print('\nNie wprowadzono żadnej wartosci.\n')
            elif r == '0': 
                czolo()
                continue
            else:
                czolo()
               # szukane_r=r.split()
                rob=list.lista(rep=r)
                if rob == []:
                    print('  Niestety brak wyników')
        elif wyb == '6':
            if rob:
                edit_file.edytuj(rob)
            else:
                czolo()
                print('\n  Błąd! Nieprawidłowy wybór\n')
                continue
                    
        elif wyb == '':
            czolo()
            print('\n  Nie wprowadzono zadnej wartości\n')
            continue  
        else:
            czolo()
            print('\n  Błąd! Nieprawidłowy wybór\n')
            continue
