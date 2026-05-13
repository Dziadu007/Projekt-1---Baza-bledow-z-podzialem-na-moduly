#Odczyt i zapis .json


import json


def odczyt():
    with open('bugs.json','r',encoding='utf-8') as plik:
        bledy = json.load(plik)
    return bledy


def zapis(bledy):
    with open('bugs.json','w',encoding='utf-8') as plik:
        json.dump(bledy, plik, ensure_ascii=False,indent=4)

