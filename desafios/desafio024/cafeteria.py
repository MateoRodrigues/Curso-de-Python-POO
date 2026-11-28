from abc import ABC, abstractmethod


class Cafeteria(ABC):
    def preparar(self):
        print(' Iniciando o Preparo '.center(40,'-'))
        print(self.ferver_agua())
        print(self.mistura())
        print(self.servir())
        print('Bebida Pronta'.center(40,'-'))
    def ferver_agua(self):
        return '1. Fervendo a água a 100 graus Celsius'
    @abstractmethod
    def mistura(self):
        pass
    @abstractmethod
    def servir(self):
        pass

class Cafe(Cafeteria):
    def preparar(self):
        return super().preparar()
    def ferver_agua(self):
        return super().ferver_agua()
    def mistura(self):
        return '2. Passando água pressurizada pelo pó de café moído.'

    def servir(self):
        return '3. Servindo uma xícara pequena.'

        
class Cha(Cafeteria):
    def preparar(self):
        return super().preparar()
    def ferver_agua(self):
        return super().ferver_agua()
    def mistura(self):
        return '2. Mergulhando o sachê de ervas na água.'

    def servir(self):
        return '3. Servindo na caneca de porcelana com limão.'


class Leite(Cafeteria):
    def preparar(self):
        return super().preparar()
    def ferver_agua(self):
        return super().ferver_agua()
    def mistura(self):
        return '2. Passando vapor pressurizado pelo bico do leite.'

    def servir(self):
        return '3. Servindo na caneca grande, já com café.'
