import hashlib
from time import sleep

from prompt_toolkit import prompt

from rich import print


class ContaBancaria:
    """Cria uma conta bancária que permite fazer saques e depósitos.
    """
    def __init__(self, id:int, titular:str, saldo:float=0, chave=''):
        self.id = id 
        self._titular = titular 
        self.__saldo = saldo 
        if chave.strip() == "":
            senha = self.pede_senha()
            self.__hash = hashlib.sha256(senha.encode()).hexdigest()
        else:
            self.__hash = hashlib.sha256(chave.encode()).hexdigest()
        
        print(f'[bold]Conta {self.id} criada com sucesso. Saldo atual de R${self.__saldo:,.2f}[/]')
    def __str__(self):
        return f'A conta {self.id} de {self._titular} tem R${self.__saldo:,.2f} de saldo.'
    def depositar(self, valor) -> None:
        print('[bold]Realizando depósito...[/]')
        sleep(0.5)
        if valor == 0:
            print('[bold][red]Não é aceitável o valor 0 para depósitos.[/]')
        self.__saldo += abs(valor)
        print(f'[bold]Depósito de R${abs(valor):,.2f} autorizado na conta {self.id}[/]')
        
    def sacar(self, valor:float, chave:str='') -> None:
        sleep(0.5)
        print('[bold]Realizando saque...[/]')
        sleep(0.5)
        if chave.strip() == '':
            chave = self.pede_senha()
            if self.validar_senha(chave):
                print(f'[bold]Saque de R${valor:,.2f} autorizado na conta {self.id}[/]')
                self.__saldo -= abs(valor)
            else:
                print('[bold][red]A senha não confere. Saque não autorizado![/]')
        else:
            if self.validar_senha(chave):
                print(f'[bold]Saque de R${valor:,.2f} autorizado na conta {self.id}[/]')
                self.__saldo -= abs(valor)

    

    def pede_senha(self) -> str:
        senha = prompt("Senha:", is_password=True)
        return str(senha)

    def validar_senha(self,chave) -> bool:
        return hashlib.sha256(chave.encode()).hexdigest() == self.__hash # Expressões de comparação retornam tipos booleanos
    @property
    def nome(self):
        return self._titular
    @nome.setter
    def nome(self, nome) -> str:
        senha = self.pede_senha()
        if self.validar_senha(senha):
            self._titular = nome
