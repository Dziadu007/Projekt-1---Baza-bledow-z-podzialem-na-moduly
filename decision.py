# W Y B O R 

def wybor(a='t',b='n'):
    while True:
        print()
        wyb=input(f'  Prosze dokonac wyboru ({a}/{b})  : ').lower()
        if wyb==a: return True
        elif wyb==b:return False
        else:
            print(f'! Błąd !    Prosze wprowadzic zakres ({a}/{b})'.center(80))
            input()
# W Y B O R 

def wybor_test(a='t',b='n', wroc=None):

    if wroc is None:    
        while True:
            print()
            wyb=input(f'  Prosze dokonac wyboru ({a}/{b})  : ').lower()
            if wyb==a: return True
            elif wyb==b:return False
            else:
                print(f'! Błąd !    Prosze wprowadzic zakres ({a}/{b})'.center(80))
                input()
    else:
        while True:
            print()
            wyb=input(f'  Prosze dokonac wyboru ({a}/{b})  Jeśli chcesz przerwac wciśnij [{wroc}] : ').lower()
            if wyb==a: return True
            elif wyb==b:return False
            elif wyb=='q':return None
            else:
                print(f'! Błąd !    Prosze wprowadzic zakres ({a}/{b}) or [{wroc}]'.center(80))
                input()
