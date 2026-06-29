import edit_text
import decision
import edit_file

c = True
strona = 1

def stronicowanie():
    c = True
    strona = 1
    while c:
        edit_text.czysc()
        print('\n',f' Strona - {strona}'.center(100),'\n')
        print('  poprzednia strona  -  [P]',' '*40,'nastepna strona  -  [N]')
        print ('\n', 'aby zakonczyc  -  [q]]'.center(100),'\n')
        wybor = decision.wybor_test('n','p','q')
        if wybor is True and strona < 10:
            strona += 1
        elif wybor is False and strona > 1:
            strona -= 1
        else:
            c = False

    input('Koniec testu')
        
def menu


