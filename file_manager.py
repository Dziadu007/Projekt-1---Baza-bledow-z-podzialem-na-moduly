#Odczyt i zapis .json


import json
import os
import shutil


def odczyt():
    with open('bugs.json','r',encoding='utf-8') as plik:
        bledy = json.load(plik)
    return bledy


def zapis(bledy):
    with open('bugs.json','w',encoding='utf-8') as plik:
        json.dump(bledy, plik, ensure_ascii=False,indent=4)


def usun(nr):
    shutil.copy2( f'Files/{nr:04}.txt',  f'Archiwum/{nr:04}.txt')
    os.remove( f'Files/{nr:04}.txt')
   