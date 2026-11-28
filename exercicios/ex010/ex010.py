from rich import print
class Avaliacao:
    def __init__(self, nome:str, disciplina:str, nota:float = 0) -> None:
        self.nome = nome 
        self.disciplina = disciplina
        self._nota = nota # Protected[Protegido(#)]

    @property
    def nota(self): # Getter
        return self._nota
    @nota.setter
    def nota(self, valor): # Setter
        if 0 <=valor <=10:
            self._nota = valor
        else:
            print('[red]Nota inválida![/]')

   