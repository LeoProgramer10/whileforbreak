import os
import random
import time

vagas = 50
faturamento = 0.0




while vagas > 0:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("⭐⭐⭐CADA INGRESSO POSSUI UM NÚMERO DA SORTE: O GANHADOR NÃO PAGA⭐⭐⭐\n" )
    entrada = int(input("               ----------Adicionar pessoas----------\n")                                )
    vagas = vagas - entrada
    
    print("\nVagas restantes: %d " %vagas)
    parar = int(input("     \t\t\t  0 - Parar\n     \t\t\t  1 - Continuar\n"))
    if vagas <=0:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("⭐⭐⭐CADA INGRESSO POSSUI UM NÚMERO DA SORTE: O GANHADOR NÃO PAGA⭐⭐⭐\n")
        print("Número de vagas esgotadas")
        
    if parar == 0:
        break


faturamento += (25 * (50 - vagas)) - 25                         
numero_sorte = random.randint(1, 50 - vagas)                     

for i in range(50 - vagas):
    
 if i == numero_sorte:
    print("\nGANHADOR: NÚMERO %d" %i)

print("Faturamento da noite: R$ %.2f" %faturamento)