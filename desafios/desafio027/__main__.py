from personagem_rpg import *

def main():
    p1 = Arqueiro(nome='Robin Hood', vida=1000)
    p2 = Guerreiro(nome='Kratos',vida=1000)
    p1.atacar(p2, 1000)
    p2.curar()
  
    


if __name__ == '__main__':
    main()