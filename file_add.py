#   D O D A W A N I E 
import file_manager
import list
import edit_list
import edit_text
import textwrap
import datetime



def dodaj(): 

    bledy = file_manager.odczyt()

#    with open('bugs.json','r',encoding='utf-8') as plik:
#        bledy = json.load(plik)

    def czolo():
        edit_text.czysc()
        print('  Z G Ł O S Z E N I E    B Ł Ę D U'.center(100))
        print('-'*100,'\n') 

#------------------------------------------------------------------------------------------------------   

    while True:
        czolo()
        print('  Proszę podaj tytuł i później opis błędu')
        print()
        tyt=input('  Tutuł błedu : ').capitalize()
        print()
        opis=input('  Prosze opisac problem : \n\n').capitalize()
        print()
        pr=edit_list.priorytet()
        print()
        repo=input('  Prosze podac dane identyfikacyjne (np. imie i nazwisko lub  nick)  zgłaszającego : \n\n').title()
        nr=(max(bugs['id'] for bugs in bledy))+1
        
        nowe_zgloszenie=[{
                "id": nr,
                "title": tyt,
                "severity": pr,
                "status": "nowy",
                "reporter": repo
             }]

        while True:
            
            czolo()
            print('  Oto nowe zgloszenie\n')
            list.lista(lis=nowe_zgloszenie)
            print()
            edit_text.tekst(opis)
#            print('Opis :'.rjust(10))
#            print(textwrap.fill(opis, width=80,initial_indent=" " * 21,subsequent_indent=" " * 21))
            
            print('\n','-'*100)
            print('  Wybierz dalsze działanie')
            print(' '*40,'- 1 - Zapisz zgloszenie')
            print(' '*40,'- 2 - Zmień tytul zgłoszenia')
            print(' '*40,'- 3 - Zmień opis zgłoszenia')
            print(' '*40,'- 4 - Nadaj inny priorytet')
            print(' '*40,'- 0 - Rezygnacja ze zgłoszenia') 
            print()
            wyb=input(' '*43)
            
            if wyb=='1':
                bledy.extend(nowe_zgloszenie)
                
            #    with open('bugs.json','w',encoding='utf-8') as plik:
            #        json.dump(bledy, plik, ensure_ascii=False,indent=4)
                
                file_manager.zapis(bledy)

                with open(f'files/{nr:04}.txt','a',encoding='utf-8') as plik:
                    plik.write(f'{datetime.datetime.now().strftime("%Y-%m-%d    %H:%M:%S")}\n')
                    plik.write('-----------------------------\n')
                    plik.write(f'status:       nowy\n')
                    plik.write(f'severity:     {pr}\n\n')
                    plik.write(f'reporter:     {repo}\n')
                    plik.write('-----------------------------\n')
                    plik.write(f'title:        {tyt}\n\n')
                    plik.write('opis:\n')
                    plik.write(f'{opis}\n')
                print('\nZgłoszenie zostało przyjęte.\n')
                return
            elif wyb=='2':
                
                print('\n','Obecny tytuł to :'.rjust(30),f' {tyt}','\n')
                nowe_zgloszenie[0]['title'] = edit_list.tytul() or nowe_zgloszenie[0]['title']

            elif wyb=='3':
                print('Obecny opis :'.rjust(10))
                print(textwrap.fill(opis, width=80,initial_indent=" " * 21,subsequent_indent=" " * 21))
                opis=input('\nProszę ponownie opisać problem :\n')
            elif wyb=='4':
                print('\n','Obecny priorytet to :'.rjust(30),f' {pr}','\n')
                nowe_zgloszenie[0]['severity'] = edit_list.priorytet() or nowe_zgloszenie[0]['severity']
              
            elif wyb=='0':
                return
            else: 
                print('! Błąd !')
        