from abc import ABC, abstractmethod


class Transporte(ABC):
    def __init__(self, distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calc_frete(self) -> float|str:
        pass


class Moto(Transporte):
    # Atributo de classe
    fator = 0.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self) -> float|int:
        self.frete = self.distancia * self.fator
        return self.frete
    
class Caminhao(Transporte):
    fator = 1.20
    def __init__(self, distancia):
        super().__init__(distancia)
    def calc_frete(self):
        if self.distancia > 50:
            self.frete = self.fator * self.distancia
            return self.frete
        else:
            return 'Raio minimo de 50km'

class Drone(Transporte):
    fator = 9.50
    def __init__(self, distancia):
        super().__init__(distancia)
    def calc_frete(self) -> float|str:
        if self.distancia < 10:
            self.frete = self.distancia * Drone.fator
            return self.frete
        else:
            return 'Raio máximo de 10km'


