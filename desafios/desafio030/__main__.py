from classes030 import Credencial
from rich.prompt import Prompt

from rich import inspect


def main():
    c = Credencial()
    c.senha = Prompt.ask("[red]Digite sua senha:[/]")
    inspect(c, methods=True, private=True)
    c.validar(Prompt.ask('[red]Digite sua senha:[/]'))

if __name__ == '__main__':
    main()