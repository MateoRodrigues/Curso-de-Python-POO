
class Retangulo:
    def __init__(self,base:int=1, altura:int=1):
        self._base = abs(base)
        self._altura = abs(altura)
        self._area = self.__calcular_area()
    @property
    def base(self):
        return self._base
    @base.setter
    def base(self, valor):
        if valor <=0:
            raise TypeError
        else:
            self._base = valor
            self.__calcular_area()
    @property
    def altura(self):
        return self._altura
    @altura.setter
    def altura(self, valor):
        if valor <=0:
            raise TypeError
        else:
            self._altura = valor
            self.__calcular_area()
    @property
    def area(self):
        return self._area
    @area.setter
    def area(self, valor):
         raise PermissionError('Você não tem permissão de mexer neste atributo!!')

    def __calcular_area(self):
        self._area = self._base * self._altura 
    @property
    def medidas(self) -> tuple[int,int]:
        return f"Base = {self._base} \nAltura = {self._altura} \nÁrea = {self._area}"
    @medidas.setter
    def medidas(self, values:tuple[int,int]=(1,1)) :
            if (values[0] <= 0) or (values[1] <=0):
                raise ValueError('O valor devem ser positivo e não deve ser igual a zero.')
            else:
                self._base, self._altura = values
                self.__calcular_area()