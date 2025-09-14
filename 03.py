# Exercício 3: Par ou ímpar
# Complete a condição para verificar se o número é par ou ímpar

numero = int(input("Digite um número: "))

if numero % 2 == 0:  # resto da divisão por 2 é 0
    print("O número é par")
else:
    print("O número é ímpar")