from funcionarios import *
from rich.traceback import install


install()
def main():
    fh = FuncionarioHorista('Carlos', valor_hora=10, qtd_horas=100)
    fh.calcular_salario()
    fh.analisar_sal()
    fm = FuncionarioMensalista('Marcos', sal_bruto = 1000)
    fm.calcular_salario()
    fm.analisar_sal()

    

if __name__ == '__main__':
    main()