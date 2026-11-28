from abc import ABC, abstractmethod
from random import randrange, choice
from rich import print

class Personagem(ABC):
    def __init__(self, nome:str, vida:int):
        self.nome:str = nome 
        self.vida:int = vida
        self.golpes:list = []
    def atacar(self,alvo:object, forca:int):
        dano:int = randrange(forca)
        print(f'[green]{self.nome}[/]({self.vida}) atacou [red]{alvo.nome}[/]({alvo.vida}) com um {choice(self.golpes)} de força {forca}')
        self.receber_dano(dano, danificado=alvo.nome)
    def receber_dano(self,dano, danificado):
        print(f'[blue]{danificado}[/] recebeu [red] dano de {dano}[/]')
    @abstractmethod
    def curar(self):
        pass

class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes:list = ['Golpe de Espada', 'Pulo Giratório']
    def curar(self):
        print(f'{self.nome} colocou uma atadura nos ferimentos  e [green]recuperou {randrange(self.vida)} pontos[/] de vida.')
        

        
class Arqueiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes:list = ['Atirou uma Flecha ', 'Atirou uma Flecha de Fogo']
    def curar(self):
            print(f'{self.nome} foi ao seu médico  e [green]recuperou {randrange(self.vida)} pontos[/] de vida.')