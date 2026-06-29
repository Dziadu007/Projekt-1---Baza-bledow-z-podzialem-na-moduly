### E D Y C J A #######################################################################################

import file_manager
import edit_text
import edit_list
import table_data
import decision
import detailed
import copy


bledy = file_manager.odczyt()
def czolo():
    edit_text.czysc()
    print('E D Y T O W A N I E'.center(100))
    print('-'*100,'\n') 



#------------------------------------------------------------------------------------------------------   

def menu_strony(strona,liczba_stron,na_stronie,wyniki):
    
    #rob_tym = []
    if len(wyniki) > na_stronie:
        if strona == 0:
            print ('nastepna strona  -  [N]  '.rjust(100))
            print (' aby zakonczyc  -  0')
        elif 0 < strona < liczba_stron - 1:
            print('  poprzednia strona  -  [P]',' '*40,'nastepna strona  -  [N]')
            print (' aby zakonczyc  -  0')
        elif strona == liczba_stron - 1:
            print ('poprzednia strona  -  [P]  '.rjust(100))
    
        
    print('\n','Wyodrębnij  -  [w]'.rjust(60),)  
    print ('\n', 'aby zakonczyc  -  [q]'.rjust(60),'\n')


    wybor=input('  prosze dokonac wyboru :  ').lower
    if wybor == 'n'.lower:
        edit_text.czysc()
        strona += 1
        return strona
    elif wybor == 'p'.lower:
        edit_text.czysc()
        strona -= 1
        return strona


    input('na razie ok'.center(100))

            
    input('Koniec testu')
        









def menu_edit(rob):

    bledy_robocze = copy.deepcopy(bledy)

    while True:
        czolo()
        table_data.lista(lis=bledy_robocze,nr=rob)

        print('\nProsze wybrac zakres zmian\n')
        print(' '*30,'- 1 -  Tytuł')
        print(' '*30,'- 2 -  Priorytet')
        print(' '*30,'- 3 -  Status')
        print(' '*30,'- 4 -  Reporter')
        print(' '*30,'- 5 -  Szczegóły zgłoszenia')
        print()
        print(' '*30,'- 8 -  Usuń zgłoszenie')
        print()
        print(' '*30,'- 0 -  Zakończ')
        print()
        wyb_e=input(' '*20+':')
        
        if wyb_e in ['1','2','3','4']:
            bledy_robocze=edit_wybor(wyb_e,rob,bledy_robocze)
        elif wyb_e == '5':
            edycja_opisu(bledy_robocze,rob)
        elif wyb_e == '8':
            usuwanie(bledy_robocze,rob)
        elif wyb_e == '0':
            return
        else: 
            continue


def edit_wybor(wyb_e,rob,bledy_robocze):
    

    plik_zmian={}

    mapa_wyb={
        '1':{'fn':edit_list.tytul,'nz':'tytul','no':"title"},
        '2':{'fn':edit_list.priorytet,'nz':'priorytet','no':"severity"},
        '3':{'fn':edit_list.status,'nz':'status','no':"status"},
        '4':{'fn':edit_list.reporter,'nz':'reporter','no':"reporter"},
    }

    ed=mapa_wyb.get(wyb_e)

    bledy_tymczasowa=copy.deepcopy(bledy_robocze)

    if len(rob) > 1:
        
        print(
            f'\n  Czy chcesz dokonać zminay {ed['nz']}u na:\n'\
            '\n  taki sam we wszystkich zgłoszeniach -- 1 --'\
            ' czy dla kazdego osobno -- 2 --\n'
            )  
            
        if decision.wybor('1','2'):
            # jeżeli zostanie wybrane 1 program bedzie edytowal wszystkie zgloszenia jednoczesnie
            
            czolo()                
            table_data.lista(lis=bledy_robocze,nr=rob)
            zmiana=ed['fn']()
            if zmiana:
                print(f'\n  Zostanie ustanowiony nowy {ed['nz']}      -      "'+zmiana+'".\n')
                for blad in bledy_tymczasowa:
                    warunek_nr= blad['id'] in rob if rob else True
                    if warunek_nr:
                        blad[ed['no']]=zmiana
                        plik_zmian[blad['id']]=(ed['no'],zmiana)
                #  lista(lis=bledy_tymczasowa,nr=rob)
            else:
                input('  nie zapisano')
                return bledy_robocze

        else:
            for blad in bledy_tymczasowa:
                warunek_nr= blad['id'] in rob if rob else True
                if warunek_nr:
                    while True:
                        czolo()
                        table_data.lista(bledy_tymczasowa,nr=[blad['id']])
                        zmiana=ed['fn']()
                        if zmiana:
                            zmiana_kopia=blad[ed['no']]
                            blad[ed['no']]=zmiana
                            print(f'\n  Zostanie ustanowiony nowy {ed['nz']}      -      "'+zmiana+'".')
                            table_data.lista(bledy_tymczasowa,nr=[blad['id']])
                            print('\n  Czy jestes pewien że chcesz dokonać zmian?')
                            if decision.wybor():
                                input('  zapisano')
                                plik_zmian[blad['id']]=(ed['no'],zmiana)
                                input()
                                break
                            else:
                                blad[ed['no']]=zmiana_kopia
                                input('  nie zapisano')
                                break
                        else:
                            input('  brak wyboru')
                            break
            czolo()
            table_data.lista(lis=bledy_robocze,nr=rob)
            print ('\n  Oto poprawione wpisy: \n')
        
        
    else:
        czolo()                
        table_data.lista(lis=bledy_robocze,nr=rob)
        zmiana=ed['fn']()
        if zmiana:
            print(f'\n  Zostanie ustanowiony nowy {ed['nz']}      -      "'+zmiana+'".\n')
            for blad in bledy_tymczasowa:
                warunek_nr= blad['id'] in rob if rob else True
                if warunek_nr:
                    blad[ed['no']]=zmiana
                    plik_zmian[blad['id']]=(ed['no'],zmiana)
        else:
            input('  nie zapisano')
            return bledy_robocze
    

    table_data.lista(lis=bledy_tymczasowa,nr=rob)
    print('\n  Czy jestes pewien że chcesz dokonać zmian?')
    if decision.wybor():                
        file_manager.zapis(bledy_tymczasowa)
        for id, (co_zmieniono,zmieniono_na) in plik_zmian.items():
            detailed.plik_opisu(id,co_zmieniono,zmieniono_na)
        input('  zapisano')
        return bledy_tymczasowa
    else:
        input('nie zapisano')
        return bledy_robocze   

def edycja_opisu(bledy_robocze,rob):

    czolo()
    if len(rob) > 1:
        print('  Uwaga!!!')
        input('  Wyswietlanie szczegółów zgłoszeń odbywa się pojedyńczo.         wciśnij Enter')
        for blad in bledy_robocze:                    
            warunek_nr= blad['id'] in rob if rob else True
            if warunek_nr:
                czolo()
                table_data.lista(bledy_robocze,nr=[blad['id']])
                print()
                edit_list.opis(blad['id'])
                print('\n  Czy chcesz dokonać zmiany opisu?')
                if decision.wybor():
                    while True:
                        czolo()
                        table_data.lista(bledy_robocze,nr=[blad['id']])
                        nowy_opis=edit_list.opis(blad['id'],zmiana_opisu=True)
                        if nowy_opis:
                            czolo()
                            print('  Dopkonano zmiany opisu\n')
                            table_data.lista(bledy_robocze,nr=[blad['id']])
                            edit_text.tekst(nowy_opis)
                            print('\n  Czy chcesz zachować zmiany?\n')
                            if decision.wybor():
                                detailed.plik_opisu(blad['id'],'opis',nowy_opis)
                                input('  Zapisano')
                                break
                            else:
                                print(
                                    '  Czy chcesz: \n\n'\
                                    '  ponownie wpisac nowy opis -- 1 --'\
                                    '  przejsc do szczegółów koejnego zgloszenia -- 2 --'
                                    ) 
                                if decision.wybor('1','2'):
                                    continue
                                else:
                                    break
                        else:
                            print(
                                '  Czy chcesz: \n\n'\
                                '  ponownie wpisac nowy opis -- 1 --'\
                                '  przejsc do szczegółów koejnego zgloszenia -- 2 --'
                                ) 
                            if decision.wybor('1','2'):
                                continue
                            else:
                                break
                else:
                    print('  Nie dokonano zmian')
                    if len(rob) > 1:
                        print('  Wciśnij Enter aby Przejść do kolejnego zgłoszenia.')
                    input()    
    
    
    
    else:
        for blad in bledy_robocze: 
            warunek_nr= blad['id'] in rob if rob else True
        if warunek_nr:
            czolo()
            table_data.lista(bledy_robocze,nr=rob)
            print()
            edit_list.opis(nr=rob[0])
            print('\n  Czy chcesz dokonać zmiany opisu?')
            if decision.wybor():
                while True:
                    czolo()
                    table_data.lista(bledy_robocze,nr=rob)
                    nowy_opis=edit_list.opis(nr=rob[0],zmiana_opisu=True)
                    if nowy_opis:
                        czolo()
                        print('  Dopkonano zmiany opisu\n')
                        table_data.lista(bledy_robocze,nr=rob)
                        edit_text.tekst(nowy_opis)
                        print('\n  Czy chcesz zachować zmiany?\n')
                        if decision.wybor():
                            detailed.plik_opisu(rob[0],'opis', nowy_opis)
                            input('  Zapisano')
                            break  
                        else:
                            print ('to jest oto miejsce')
                            continue  
                    else:
                        print(
                            '  nie dokonanao żadnych zmian: \n\n'\
                            '  chcesz ponownie wpisac nowy opis     -- 1 --\n'\
                            '  czy chcesz zakończyć                 -- 2 --'
                            ) 
                        if decision.wybor('1','2'):
                            continue
                        else:
                            break
            else:
                print('  Nie dokonano zmian')
                if len(rob) > 1:
                    print('  Wciśnij Enter aby Przejść do kolejnego zgłoszenia.')
                input()    



def usuwanie(bledy_robocze,rob):
    lista_usunietych=[]
    for n in rob:
        czolo()
        table_data.lista(lis=bledy_robocze,nr={n})
        print(
            '\n\n  Czy chcesz usunąć dany wpis?\n\n'\
            '  USUŃ   -- 1 --\n'\
            '  anuluj -- 0 --'
        )
        if decision.wybor(a='1',b='0'):
            for blad in bledy_robocze:                    
                if blad["id"] == n:
                    lista_usunietych.append(blad)
                    bledy_robocze.remove(blad)
                    file_manager.usun(n)
                    print('  Zgłoszenie zeostało usunięte.')
                    
                    input()


    czolo()
    table_data.lista(lis=lista_usunietych)
    table_data.lista(lis=bledy_robocze)
    input()
            


                    







#------------------------------------------------------------------------------------------------------   
    
def edytuj(rob):

#    with open('bugs.json','r',encoding='utf-8') as plik:
#        bledy = json.load(plik)

    bledy = file_manager.odczyt()

    def czolo():
        edit_text.czysc()
        print('E D Y T O W A N I E'.center(100))
        print('-'*100,'\n') 

    czolo()
    table_data.lista(nr=rob)
    if len(rob) > 1:
        print('\nProsze wybierz nr. Id wpisów które chcesz edytować.\n' \
        'Poszczególne nr oddziel spacją. Jesli chcesz edytować wszystkie: wpisz - 0 -\n' \
        'Brak wyboru spowoduje przerwanie procesu i powrót do wyszukiwania\n')
        while True:
            wyb_id=input(' '*20+':').strip()
            if wyb_id == '': return
            elif wyb_id == '0':
                lis_rob=rob
                break
            else:
                try:
                    lis_rob=set(map(int,wyb_id.split()))
                    if lis_rob.issubset(set(rob)):   #  .issubset sprawdza czy wszystkie liczby z lis_rob są w rob
                        break
                    else:
                        blad=lis_rob-set(rob)
                        print(f'Wskazane liczby nie występują w wynikach wyszukiwania :',' , '.join(map(str,blad)))
                        continue
                except ValueError:
                    print('bląd!!! Wpisz liczby')
                    continue

        menu_edit(rob=set(lis_rob))
        return
    else:
        menu_edit(rob)
        return
      