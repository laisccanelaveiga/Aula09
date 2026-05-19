import random
import os
from auxiliar.operacoes import dobro, triplo, quadrado, metade

num = random.randint(1, 50)

print('\n#### MENU DE OPÇÕES ####')
print("-"*25)

print(f'Número Escolhido: {num}')
escolha = int(input('[1] - Dobro\n[2] - Triplo\n[3] - Quadrado:\n[4] - Metade\n'))
os.system("cls")

match escolha:
    case 1:
        print("\nOperação - Dobro")
        resultado = dobro(num)

    case 2:
        print("\nOperação - Triplo")
        resultado = triplo(num)
    
    case 3:
        print("\nOperação - Quadrado")
        resultado = quadrado(num)
    
    case 4:
        print("\nOperação - Metade")
        resultado = metade(num)

    case _:
        resultado = print("Opção Inválida")

       

print(f"Número escolhido - {num}")
print(f'Resultado: {resultado}')






