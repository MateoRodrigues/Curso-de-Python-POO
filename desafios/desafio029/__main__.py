from classes029 import Diario
from rich import inspect
def main():
    d = Diario('Senha')
    d.escrever('Primeiro dia de aula')
    d.escrever('Na faculdade')
    d.escrever('Foi muito legal!')
    d.ler('Senha')
    # inspect(d,private=True, methods=True)


if __name__ == '__main__':
    main()