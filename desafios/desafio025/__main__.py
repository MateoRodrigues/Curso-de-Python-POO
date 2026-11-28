from transporte import *
from rich import print
from rich.table import Table

def main():
    dist = 100
    viagem = [Moto(dist), Caminhao(dist), Drone(dist)]
    #print(f"Frete de {type(entrega).__name__} em {dist}km = {entrega.calc_frete()}")
    tabela = Table(title='Tabela de Fretes')
    tabela.add_column('Distância', style='red')
    tabela.add_column('Tipo', style='blue')
    tabela.add_column('Frete', style='green')
    for linha in range(len(viagem)):
        frete = viagem[linha].calc_frete()
        tabela.add_row(f'{dist}km', f'{type(viagem[linha]).__name__}', f'R${frete:.2f}' if type(frete) == float else f'{frete}' )
    print(tabela)


if __name__ == '__main__':
    main()