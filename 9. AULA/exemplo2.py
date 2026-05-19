import random
import os
from auxiliar.operacoesfundamentais import soma, subtracao, multi, div

#Início
# os.system('cls')

print("======= FAÇA AQUI O SEU CÁLCULO =======")
# n1 = float(input("Informe o primeiro número: "))
# n2 = float(input("Informe o segundo número: "))

n1 = random.randint(10,20)
n2 = random.randint(1,10)

# os.system('cls')
print(f'Primeiro nº - {n1}\nSegundo nº - {n2}')
escolha = int(input("\nInforme a operação desejada: \n[1] Soma\n[2] Subtração\n[3] Multiplicação\n[4] Divisão\n\nOpção: "))

match escolha:
    case 1:
        print("\nOperação SOMA")
        resultado = soma(n1,n2)
    
    case 2:
        print("\nOperação SUBTRAÇÃO")
        resultado = subtracao(n1,n2)
    
    case 3:
        print("\nOperação MULTIPLICAÇÃO")
        resultado = multi(n1,n2)

    case 4:
        print("\nOperação DIVISÃO")
        resultado = div(n1,n2)
    
    case _:
        resultado = print("\nOperação inválida")

if resultado != None:
    print(f'Resultado: {resultado}')

