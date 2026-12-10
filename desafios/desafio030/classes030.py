import hashlib


class Credencial:
    def __init__(self):
        self.__hash = 0 
    @property
    def senha(self):
        return self.__hash
    @senha.setter
    def senha(self, senha:str):
        self.__hash = hashlib.sha256(senha.encode()).hexdigest()
    def validar(self,senha):
        if hashlib.sha256(senha.encode()).hexdigest() == self.__hash:
            print(True)
        else: 
            print(False)
