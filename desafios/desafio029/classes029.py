from rich import print
class Diario:
    def __init__(self, senha:str):
        self.__segredos:list = []
        self.__senha:str = senha
        self.senha = PermissionError('Ninguém tem permissão de ver a senha.')

    def escrever(self, msg:str) -> None:
        self.__segredos.append(msg)

    def ler(self, senha) -> None:
        if senha == self.__senha:
            print('[bold][green] Diário LIBERADO![/]')
            for numero_linha, linha in enumerate(self.__segredos):
                print(f'{numero_linha+1} - {linha}')
        else:
            raise PermissionError('Senha inválida! Você não pode ler o diário!!!')


