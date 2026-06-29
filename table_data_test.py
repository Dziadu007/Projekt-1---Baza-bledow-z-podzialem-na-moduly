#Lista
import file_manager
import edit_text
import operator
import edit_file


def lista(lis=None,p='',wp=1,s='',ws=1,k=0,sz='',nr='',rep='',r=False,strona=0,na_stronie=5):
    
    if lis == None:
        lis = file_manager.odczyt()

#        with open('bugs.json','r',encoding='utf-8') as plik:
#           lis = json.load(plik)

    """
    -p- definiuje priorytet
        1  niski
        2  średni
        3  wysoki
	-s- definiuje ktory status, 
	    1  nowy					   
	    2  w trakcie
	    3  zamknięty
	-wp- i -ws- czy chcemy go pominac, czy wyroznic
		operator.ne    →   !=
		operator.eq    →   ==
	-k- wyznacza warunek sortowania
	-r- jego kierunek
    -sz- szukana wg tytulu
    -nr- szukanie wg numeru
    -rep- szukanie wg zglaszajacego
        
	"""
    mapa={
        'p':{1:'niski',2:'średni',3:'wysoki'},
        's':{1:'nowy',2:'otwarty',3:'w trakcie',4:'zamknięty'},
        'w':{0:operator.ne,1:operator.eq},
        'k':{0:lambda x: x['id'],1:lambda x: x['severity'],2:lambda x: x['status']}
    }

    s=mapa['s'].get(s,'')                   # pusty status, czyli żaden nie będzie równy
    p=mapa['p'].get(p,'')                   # pusty status, czyli żaden nie będzie równy
    wp=mapa['w'].get(wp,lambda a,b: True)   # zawsze przepuszcza
    ws=mapa['w'].get(ws,lambda a,b: True)   # zawsze przepuszcza
    rob=[]
    rob_strony=[]
    wyniki=[]
       
    klucz=mapa['k'].get(k,0)                # domyślnie sortuj po ID

    for dane in sorted(lis,key=klucz,reverse=bool(r)):
        id,t,se,st,re=dane.values()
        t=t[:43]
#        warunek_tytul = True if not sz else any(slowo in t.lower() for slowo in sz.lower().split())
        warunek_tytul = True if not sz else any(slowo in edit_text.u_tekst(t) for slowo in edit_text.u_tekst(sz).split())
        warunek_nr = id in nr if nr else True
#        warunek_rep = True if not rep else any(slowo in re.lower() for slowo in rep.lower().split())
        warunek_rep = True if not rep else any(slowo in edit_text.u_tekst(re).lower() for slowo in edit_text.u_tekst(rep).lower().split())
        if (not p or wp(se, p)) and (not s or ws(st,s)):
            if warunek_tytul and warunek_nr and warunek_rep:
                rob.append(id)
                wyniki.append(dane)
#                print(' ║'+f'{id:04}'.center(6)+'║'+f' {t}'.ljust(45) +'║'+f'{se}'.center(11)+'║'+f'{st}'.center(11)+'║'+f' {re}'.ljust(20)+'║') 
    
    

    if strona >= len(wyniki)/na_stronie:
        print(f'  Podana strona "{strona}" nie istnieje')
    else:
        while True:

            start = strona * na_stronie
            koniec = start + na_stronie

            if wyniki:
                print(' ╔'+'═'*6+'╦'+'═'*45+'╦'+'═'*11+'╦'+'═'*11+'╦'+'═'*20+'╗')
                print(' ║'+'ID'.center(6)+'║'+'Opis bledu'.center(45) +'║'+'Priorytet'.center(11)+'║'+'Status'.center(11)+'║'+'Reporter'.center(20)+'║')
                print(' ╠'+'═'*6+'╬'+'═'*45+'╬'+'═'*11+'╬'+'═'*11+'╬'+'═'*20+'╣')

                for dane in wyniki[start:koniec]:
                    id,t,se,st,re = dane.values()
                    t=t[:43]
                    rob_strony.append(id)
                    print(' ║'+f'{id:04}'.center(6)+'║'+f' {t}'.ljust(45) +'║'+f'{se}'.center(11)+'║'+f'{st}'.center(11)+'║'+f' {re}'.ljust(20)+'║')
            
                print(' ╚'+'═'*6+'╩'+'═'*45+'╩'+'═'*11+'╩'+'═'*11+'╩'+'═'*20+'╝')
                if len(wyniki) <= na_stronie:
                    print(f'  ({len(wyniki)} rekordów)'.rjust(100))
                    input()
                else:   
                    liczba_stron = (len(wyniki) + na_stronie - 1) // na_stronie
                    print(f'  Strona {strona + 1}/{max(1, liczba_stron)} 'f'({len(wyniki)} rekordów)')
                    print()
                strona = edit_file.menu_strony(strona,liczba_stron,na_stronie,wyniki)
            
            '''
                    Dodać zaleznosc : 
                        jeżeli liczba wynikow jest mniejsza niz na_stronie to nieporzebna jest menu zmiany strony.
                        wydaje mi sie na razei ze powinienem to dodac do funkcji edit_file.menu_strony

            '''    

            
            '''
                    if strona == 0:
                        print ('nastepna strona  -  [N]  '.rjust(100))
                        print (' aby zakonczyc  -  0')
                    elif 0 < strona < liczba_stron - 1:
                        print('  poprzednia strona  -  [P]',' '*40,'nastepna strona  -  [N]')
                        print (' aby zakonczyc  -  0')
                    elif strona == liczba_stron - 1:
                        print ('poprzednia strona  -  [P]  '.rjust(100))

                        
#############################################################################
                    print(' '*40,rob_strony)  
#############################################################################
# test
# ###########################################################################
                    
                    kierunek=input().lower()
                    if kierunek == 'n' and strona < liczba_stron - 1:
                        strona += 1
                        rob_strony=[]
                        continue
                    elif kierunek == 'p' and strona > 0:
                        strona -= 1
                        continue
                        rob_strony=[]
                    elif kierunek == '0':
                        print('koniec')
                        input()
                        return rob
                    else:
                        print('Błąd')
                        continue
            else:
                print('Nie znaleziono')
        '''
            
    return rob, rob_strony, wyniki, strona

#########
#
#   rob_strony dodany aby przechowywal w pamieci nr aktualnie wyswietlanych rekordow.
