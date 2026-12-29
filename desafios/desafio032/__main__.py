from classe032 import ContaBancaria

from rich import inspect


def main():
    c1 = ContaBancaria(123,'Matheus',1000)
    c1.depositar(-50)
    c1.sacar(300,chave='1234')
    c1.nome = 'Malaquias'
    inspect(c1,methods=True, private=True)

if __name__ == "__main__":
    main()