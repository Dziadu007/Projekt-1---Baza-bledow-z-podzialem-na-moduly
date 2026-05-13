import textwrap
import unicodedata
import os


def czysc():
    os.system('cls' if os.name == 'nt' else 'clear')


def tekst(tekst):
    print('Opis :'.rjust(10))
    print(textwrap.fill(tekst, width=80,initial_indent=" " * 21,subsequent_indent=" " * 21))


def u_tekst(tekst):
    tekst = tekst.replace('ł', 'l').replace('Ł', 'L')
    return ''.join(
        c for c in unicodedata.normalize('NFD', tekst)
        if unicodedata.category(c) != 'Mn'
    ).lower()