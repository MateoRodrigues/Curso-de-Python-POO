from cafeteria import *
from rich.traceback import install

install()


def main():
    bebida = Leite()
    bebida.preparar()


if __name__ == '__main__':
    main()