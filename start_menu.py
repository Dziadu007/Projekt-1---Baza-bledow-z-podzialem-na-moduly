# S T A R T 

import edit_text
import file_add
import table_data
import finder

def start(): 

    def czolowka():
        edit_text.czysc()
        print('Autor: Łukasz Dziedzic'.rjust(100))
        print('-'*100,'\n'*4)
        print('Baza zgłoszeń błędów'.center(100))
        print('\n'*4,'-'*100)

#------------------------------------------------------------------------------------------------------   

    def menu():
        print('\n'*2,'MENU'.center(100))
        print('\n',('-'*60).center(100),'\n'*1)
        print(' '*20,'1. Dodaj błąd')
        print(' '*20,'2. Przeglądaj błędy')
        print(' '*20,'3. Wyszukaj')
        print(' '*20,'4. Statystyki')

        print(' '*20,'0. Zakończ')
        print()
        wyb = input(' '*19+': ')
        if wyb == '1': file_add.dodaj()
        elif wyb == '2': 
            edit_text.czysc()
            print('L I S T A    B Ł Ę D Ó W'.center(100))
            print('-'*100,'\n') 
            table_data.lista()

        elif wyb == '3': finder.wyszukiwanie()
        elif wyb == '4': input('ok')
        elif wyb == '0': return        
        else:
            print('błąd')
            input()

    while True:
        czolowka()
        menu()



        input()
'''
menu listy 

- zmien status
- zmien priorytet
- zmien tytul zgloszenia
- wyswietl szczegoly zgloszenia
- usun
- zapisz do pliku

'''