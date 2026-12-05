class Termostato:
    def __init__(self):
        self.__temperatura:float = 16 # Privado[private(-)]
    @property
    def temperatura(self):
        return self.__temperatura
    @temperatura.setter
    def temperatura(self, valor:float): 
        if '.' in str(valor):
            if str(valor)[-1] == '5' or str(valor)[-1] == '0':
                self.__validar_temperatura(valor)
            else:
                raise ValueError('O incremento é 0.5!')
        elif str(valor).isnumeric():
            self.__validar_temperatura(valor)
        else:
            raise TypeError('Somente números devem ser colocados')

    def __validar_temperatura(self,valor:float):
        if valor <= 16:
            self.__temperatura = 16
        elif 16 < valor < 30:
            self.__temperatura = valor
        elif valor >= 30:
            self.__temperatura = 30
    @property
    def ftemperatura(self):
        return f'{self.__temperatura}ºC'
        
