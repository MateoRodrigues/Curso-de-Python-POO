from abc import ABC, abstractmethod

from rich.panel import Panel

from rich import print


class Funcionario(ABC):
    def __init__(self, nome:str):
        self.nome:str = nome
        self.sal_bruto:float|int = 0
        self.salario:float|int = 0
        self.sal_min:int = 1612
        self.inss:float = 7.5
    def analisar_sal(self):
        mensagem = f'O salário de [blue]{self.nome}[/] ([violet]{self.__class__.__name__}[/]) é de [green]{self.sal_bruto}[/] e corresponde a [yellow]R${self.salario / self.sal_min:.1f} salários mínimos.[/]'
        self.panel = Panel(mensagem,title='Análise de Salário', width=50)
        print(self.panel)
    @abstractmethod
    def calcular_salario():
        pass


class FuncionarioHorista(Funcionario):
    def __init__(self, nome, valor_hora:float, qtd_horas:int):
        super().__init__(nome)
        self.valor_hora:float|int = valor_hora
        self.qtd_horas:float|int = qtd_horas

    def calcular_salario(self):
        if (self.valor_hora > 0) and (self.qtd_horas > 0):
            self.sal_bruto = self.valor_hora * self.qtd_horas
            self.salario = self.sal_bruto - (self.sal_bruto * ( self.inss / 100))


class FuncionarioMensalista(Funcionario):
    def __init__(self, nome, sal_bruto: float|int):  # noqa: PYI041
        super().__init__(nome)
        self.sal_bruto = sal_bruto
    def calcular_salario(self):
        print(self.sal_bruto)
        self.salario = self.sal_bruto - (self.sal_bruto * ( self.inss / 100))
            
            




         
    
