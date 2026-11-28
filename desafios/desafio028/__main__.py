from classes028 import Termostato
from rich import inspect
def main():
    t = Termostato()
    t.temperatura = 21.2
    inspect(t,private=True)
    print(f'A temperatura atual é de {t.ftemperatura}')


if __name__ == '__main__':
    main()